"""
CFO Silvia Content Factory — Manual Review & Approval

After a batch runs, articles land in output/ with status 'pending_review'.
This script lets you review, approve, or reject each article before it gets
registered in the database and marked ready for publishing.

Usage:
    python3 review.py                    # Review today's batch
    python3 review.py --date 2026-04-01  # Review a specific date
    python3 review.py --approve-all      # Approve all pending articles
    python3 review.py --status           # Show review status for today
"""

import json
import sys
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from config import OUTPUT_DIR, DB_PATH
from db.init_db import get_connection, init_database


REVIEW_STATUSES = ["pending_review", "approved", "rejected", "needs_revision"]


def _get_batch_dir(target_date: date) -> Path:
    return OUTPUT_DIR / target_date.isoformat()


def _load_review_state(batch_dir: Path) -> dict:
    """Load or create the review state file for a batch."""
    review_file = batch_dir / "review_state.json"
    if review_file.exists():
        return json.loads(review_file.read_text())
    return {}


def _save_review_state(batch_dir: Path, state: dict):
    review_file = batch_dir / "review_state.json"
    review_file.write_text(json.dumps(state, indent=2))


def get_pending_articles(target_date: date = None) -> list[dict]:
    """Get all articles from a batch that need review."""
    target = target_date or date.today()
    batch_dir = _get_batch_dir(target)

    if not batch_dir.exists():
        print(f"No batch found for {target.isoformat()}")
        return []

    review_state = _load_review_state(batch_dir)
    articles = []

    for article_dir in sorted(batch_dir.iterdir()):
        if not article_dir.is_dir():
            continue
        slug = article_dir.name
        md_file = article_dir / f"{slug}.md"
        if not md_file.exists():
            continue

        status = review_state.get(slug, {}).get("status", "pending_review")
        text = md_file.read_text()
        word_count = len(text.split())

        # Extract title
        import re
        title_match = re.search(r'^#\s+(.+)$', text, re.MULTILINE)
        title = title_match.group(1) if title_match else slug

        meta_file = article_dir / f"{slug}-meta.json"
        meta = json.loads(meta_file.read_text()) if meta_file.exists() else {}

        articles.append({
            "slug": slug,
            "title": title,
            "type": meta.get("article_type", "unknown"),
            "word_count": word_count,
            "status": status,
            "reviewed_at": review_state.get(slug, {}).get("reviewed_at"),
            "reviewer_notes": review_state.get(slug, {}).get("notes", ""),
            "path": str(md_file),
        })

    return articles


def show_status(target_date: date = None):
    """Print the review status for a batch."""
    articles = get_pending_articles(target_date)
    target = target_date or date.today()

    if not articles:
        return

    print(f"\n{'=' * 72}")
    print(f"  REVIEW STATUS: {target.isoformat()}")
    print(f"{'=' * 72}\n")

    approved = sum(1 for a in articles if a["status"] == "approved")
    rejected = sum(1 for a in articles if a["status"] == "rejected")
    pending = sum(1 for a in articles if a["status"] == "pending_review")
    revision = sum(1 for a in articles if a["status"] == "needs_revision")

    for a in articles:
        icon = {
            "approved": "  APPROVED",
            "rejected": "  REJECTED",
            "pending_review": "  PENDING ",
            "needs_revision": "  REVISION",
        }.get(a["status"], "  ???     ")

        print(f"  {icon}  {a['slug']:38s}  {a['word_count']:,}w  {a['type']}")
        if a["reviewer_notes"]:
            print(f"           Note: {a['reviewer_notes']}")

    print(f"\n  Approved: {approved}  |  Pending: {pending}  |  Revision: {revision}  |  Rejected: {rejected}")
    print(f"  Total: {len(articles)}")

    if pending == 0 and revision == 0 and approved > 0:
        print(f"\n  All articles reviewed. {approved} approved, ready to publish.")
    elif pending > 0:
        print(f"\n  {pending} article(s) still need review.")
    print()


def review_article(slug: str, action: str, notes: str = "", target_date: date = None):
    """Approve, reject, or flag an article for revision."""
    target = target_date or date.today()
    batch_dir = _get_batch_dir(target)

    if action not in ("approve", "reject", "revise"):
        print(f"Invalid action: {action}. Use: approve, reject, revise")
        return

    status_map = {
        "approve": "approved",
        "reject": "rejected",
        "revise": "needs_revision",
    }

    review_state = _load_review_state(batch_dir)
    review_state[slug] = {
        "status": status_map[action],
        "reviewed_at": datetime.now().isoformat(),
        "notes": notes,
    }
    _save_review_state(batch_dir, review_state)

    print(f"  {slug}: {status_map[action]}" + (f" — {notes}" if notes else ""))


def approve_all(target_date: date = None):
    """Approve all pending articles in a batch."""
    articles = get_pending_articles(target_date)
    target = target_date or date.today()
    batch_dir = _get_batch_dir(target)
    review_state = _load_review_state(batch_dir)

    count = 0
    for a in articles:
        if a["status"] in ("pending_review", "needs_revision"):
            review_state[a["slug"]] = {
                "status": "approved",
                "reviewed_at": datetime.now().isoformat(),
                "notes": "Bulk approved",
            }
            count += 1
            print(f"  Approved: {a['slug']}")

    _save_review_state(batch_dir, review_state)
    print(f"\n  {count} article(s) approved.")


def publish_approved(target_date: date = None):
    """Register approved articles in the database (makes them live)."""
    import re
    import uuid

    articles = get_pending_articles(target_date)
    target = target_date or date.today()

    approved = [a for a in articles if a["status"] == "approved"]
    if not approved:
        print("No approved articles to publish.")
        return

    if not DB_PATH.exists():
        init_database()

    conn = get_connection()
    published = 0

    for a in approved:
        text = Path(a["path"]).read_text()
        word_count = len(text.split())
        summary = text[:200].replace("\n", " ").strip()
        article_id = uuid.uuid4().hex
        now = datetime.now().isoformat()

        try:
            conn.execute(
                """INSERT OR IGNORE INTO articles
                   (id, published_at, updated_at, article_type, primary_keyword,
                    ticker, title, url_slug, word_count, summary_200, full_text,
                    writer_variant, status)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'published')""",
                (article_id, now, now, a["type"], a["slug"].replace("-", " "),
                 None, a["title"], a["slug"], word_count, summary, text, "A"),
            )
            published += 1
            print(f"  Published: {a['slug']}")
        except Exception as e:
            print(f"  Failed: {a['slug']} — {e}")

    conn.commit()
    conn.close()
    print(f"\n  {published} article(s) published to database.")


# ── CLI ─────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="CFO Silvia — Article Review & Approval")
    parser.add_argument("--date", type=str, default=None, help="Batch date (YYYY-MM-DD)")
    parser.add_argument("--status", action="store_true", help="Show review status")
    parser.add_argument("--approve-all", action="store_true", help="Approve all pending articles")
    parser.add_argument("--publish", action="store_true", help="Publish approved articles to DB")
    parser.add_argument("--approve", type=str, help="Approve a specific article by slug")
    parser.add_argument("--reject", type=str, help="Reject a specific article by slug")
    parser.add_argument("--revise", type=str, help="Flag an article for revision by slug")
    parser.add_argument("--notes", type=str, default="", help="Reviewer notes (use with --approve/--reject/--revise)")
    args = parser.parse_args()

    target = date.fromisoformat(args.date) if args.date else date.today()

    if args.approve_all:
        approve_all(target)
    elif args.publish:
        publish_approved(target)
    elif args.approve:
        review_article(args.approve, "approve", args.notes, target)
    elif args.reject:
        review_article(args.reject, "reject", args.notes, target)
    elif args.revise:
        review_article(args.revise, "revise", args.notes, target)
    else:
        show_status(target)
