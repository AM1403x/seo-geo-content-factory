"""
CFO Silvia Content Factory — Skill Sync Validator

Verifies that the skill files (authoritative references) are properly
reflected in the agent prompts and check scripts. Run this after updating
any skill file to ensure nothing is out of sync.

Usage:
    python3 skill_sync.py           # Full sync check
    python3 skill_sync.py --fix     # Show what needs updating
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from skills import (
    SKILL_FILES,
    SKILL_TO_AGENTS,
    SKILL_TO_CHECKS,
    load_skill,
    get_banned_words,
    get_banned_phrases,
    get_banned_transitions,
    get_viz_color_palette,
    get_viz_types,
    validate_skill_prompt_sync,
)
from config import PROMPTS_DIR


def check_banned_word_sync():
    """Verify banned words in humanizer skill match CHECK 1 script."""
    print("\n  Checking banned word sync (humanizer -> post_simplifier_scan.py)...")

    skill_words = set(w.lower().strip() for w in get_banned_words() if w)
    check_file = Path("checks/post_simplifier_scan.py")
    check_text = check_file.read_text()

    # Extract words from the Python list in the check script
    import re
    in_list = False
    check_words = set()
    for line in check_text.split('\n'):
        if 'BANNED_WORDS' in line and '=' in line:
            in_list = True
            continue
        if in_list:
            if line.strip() == ']':
                break
            match = re.search(r'"([^"]+)"', line)
            if match:
                check_words.add(match.group(1).lower().strip())

    in_skill_not_check = skill_words - check_words
    in_check_not_skill = check_words - skill_words

    if in_skill_not_check:
        print(f"    MISSING from CHECK 1: {len(in_skill_not_check)} words")
        for w in sorted(in_skill_not_check)[:10]:
            print(f"      + {w}")
    if in_check_not_skill:
        print(f"    EXTRA in CHECK 1 (not in skill): {len(in_check_not_skill)} words")
        for w in sorted(in_check_not_skill)[:10]:
            print(f"      - {w}")
    if not in_skill_not_check and not in_check_not_skill:
        print(f"    OK: {len(skill_words)} words match between skill and CHECK 1")


def check_palette_sync():
    """Verify SVG palette in visualizer skill matches config.py."""
    print("\n  Checking palette sync (visualizer -> config.py)...")

    from config import SVG_COLORS
    skill_colors = get_viz_color_palette()

    config_vals = set(SVG_COLORS.values())
    skill_vals = set(skill_colors.values())

    missing = skill_vals - config_vals
    extra = config_vals - skill_vals

    if missing:
        print(f"    MISSING from config.py: {missing}")
    if extra:
        print(f"    EXTRA in config.py (not in skill): {extra}")
    if not missing and not extra:
        print(f"    OK: {len(config_vals)} colors match")


def check_prompt_sync():
    """Verify each agent prompt contains key elements from its skill."""
    print("\n  Checking prompt sync...")

    for skill_name in SKILL_TO_AGENTS:
        results = validate_skill_prompt_sync(skill_name)
        for agent, issues in results.items():
            if issues == ["OK"]:
                print(f"    {agent}: OK")
            else:
                print(f"    {agent}: ISSUES")
                for issue in issues:
                    print(f"      - {issue}")


def full_check():
    print("=" * 60)
    print("  SKILL SYNC VALIDATION")
    print("=" * 60)

    # 1. Check all skill files exist
    print("\n  Skill files:")
    all_exist = True
    for name, path in SKILL_FILES.items():
        exists = path.exists()
        size = path.stat().st_size if exists else 0
        print(f"    {name:20s} {'OK' if exists else 'MISSING':8s} {size:>7,} bytes")
        if not exists:
            all_exist = False

    if not all_exist:
        print("\n  Cannot continue — missing skill files.")
        return

    # 2. Check prompt sync
    check_prompt_sync()

    # 3. Check banned word sync
    check_banned_word_sync()

    # 4. Check palette sync
    check_palette_sync()

    # 5. Summary
    print(f"\n{'=' * 60}")
    print("  Skill connections:")
    for skill_name in SKILL_TO_AGENTS:
        agents = SKILL_TO_AGENTS[skill_name]
        checks = SKILL_TO_CHECKS.get(skill_name, [])
        targets = agents + checks
        print(f"    {skill_name:20s} -> {', '.join(targets)}")
    print(f"{'=' * 60}")


if __name__ == "__main__":
    full_check()
