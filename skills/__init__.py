"""
CFO Silvia Content Factory — Skills Loader

Skills are the authoritative reference documents that define how each part of
the pipeline works. When there's a conflict between a prompt file and a skill
file, the skill file wins.

Three skills:
  - content-factory-spec-v4.md  → Master spec (pipeline, article types, dedup)
  - humanizer-v3.md             → 56 anti-AI patterns, banned lists, auditor checklist
  - article-visualizer.md       → 4-agent viz pipeline, SVG rules, 20-point audit

The prompts in prompts/ are DERIVED from these skills. If you update a skill,
you must regenerate the affected prompts.
"""

from pathlib import Path

SKILLS_DIR = Path(__file__).parent

SKILL_FILES = {
    "spec": SKILLS_DIR / "content-factory-spec-v4.md",
    "humanizer": SKILLS_DIR / "humanizer-v3.md",
    "visualizer": SKILLS_DIR / "article-visualizer.md",
}

# Which skills feed which agents
SKILL_TO_AGENTS = {
    "spec": [
        "agent_01_researcher",
        "agent_02_research_auditor",
        "agent_06_fact_checker",
    ],
    "humanizer": [
        "agent_03_writer",
        "agent_04_writeup_auditor",
        "agent_05_simplifier",
    ],
    "visualizer": [
        "agent_07_viz_strategist",
        "agent_08_viz_craftsman",
        "agent_09_viz_design_critic",
        "agent_10_viz_integrator",
    ],
}

# Which skills feed which check scripts
SKILL_TO_CHECKS = {
    "humanizer": [
        "checks/post_simplifier_scan.py",   # CHECK 1: banned word list comes from humanizer
        "checks/post_viz_scan.py",           # CHECK 3: reuses CHECK 1's banned list
    ],
    "spec": [
        "checks/compliance_scan.py",         # CHECK 2: compliance patterns from spec
    ],
}


def load_skill(name: str) -> str:
    """Load a skill file by name. Returns the full text."""
    path = SKILL_FILES.get(name)
    if not path or not path.exists():
        raise FileNotFoundError(f"Skill not found: {name}. Available: {list(SKILL_FILES.keys())}")
    return path.read_text(encoding="utf-8")


def get_banned_words() -> list[str]:
    """Extract the complete banned word list from the humanizer skill."""
    text = load_skill("humanizer")
    # Find the COMPLETE BANNED WORD LIST section
    start = text.find("## COMPLETE BANNED WORD LIST")
    if start == -1:
        start = text.find("COMPLETE BANNED WORD LIST")
    if start == -1:
        return []

    end = text.find("## COMPLETE BANNED PHRASE LIST", start)
    if end == -1:
        end = text.find("COMPLETE BANNED PHRASE LIST", start)
    if end == -1:
        end = start + 2000

    section = text[start:end]
    # Extract words (comma-separated after "Never use any of the following")
    import re
    # Find the line with all the words
    words_match = re.search(r'Never use.*?:\s*\n\n(.+?)(?:\n\n---|\n\n##)', section, re.DOTALL)
    if words_match:
        raw = words_match.group(1)
        words = [w.strip().rstrip(',') for w in raw.split(',')]
        words = [w for w in words if w and not w.startswith('(')]
        return words
    return []


def get_banned_phrases() -> list[str]:
    """Extract the complete banned phrase list from the humanizer skill."""
    text = load_skill("humanizer")
    start = text.find("## COMPLETE BANNED PHRASE LIST")
    if start == -1:
        start = text.find("COMPLETE BANNED PHRASE LIST")
    if start == -1:
        return []

    end = text.find("## BANNED TRANSITION OPENERS", start)
    if end == -1:
        end = text.find("BANNED TRANSITION OPENERS", start)
    if end == -1:
        end = start + 3000

    section = text[start:end]
    import re
    phrases = re.findall(r'"([^"]+)"', section)
    return phrases


def get_banned_transitions() -> list[str]:
    """Extract the complete banned transition openers from the humanizer skill."""
    text = load_skill("humanizer")
    start = text.find("## BANNED TRANSITION OPENERS")
    if start == -1:
        start = text.find("BANNED TRANSITION OPENERS")
    if start == -1:
        return []

    end = text.find("## QUICK REFERENCE", start)
    if end == -1:
        end = text.find("QUICK REFERENCE", start)
    if end == -1:
        end = start + 2000

    section = text[start:end]
    lines = section.strip().split('\n')
    transitions = []
    for line in lines:
        line = line.strip().rstrip(',')
        if line and not line.startswith('#') and not line.startswith('Never') and not line.startswith('---'):
            # Split by comma for comma-separated lists
            for part in line.split(','):
                part = part.strip()
                if part and len(part) > 2:
                    transitions.append(part)
    return transitions


def get_viz_color_palette() -> dict[str, str]:
    """Extract the SVG color palette from the visualizer skill."""
    text = load_skill("visualizer")
    import re
    colors = {}
    for match in re.finditer(r'(\w[\w\s]*?):\s*(#[0-9A-Fa-f]{6})', text):
        name = match.group(1).strip().lower().replace(' ', '_')
        colors[name] = match.group(2)
    return colors


def get_viz_types() -> list[str]:
    """Extract the list of visualization types from the visualizer skill."""
    text = load_skill("visualizer")
    import re
    types = re.findall(r'\*\*TYPE \d+: (.+?)\*\*', text)
    return types


def validate_skill_prompt_sync(skill_name: str) -> dict:
    """Check that prompts derived from a skill contain its key elements.

    Returns a dict of {agent_name: [missing_elements]}.
    """
    from config import PROMPTS_DIR

    skill_text = load_skill(skill_name)
    agents = SKILL_TO_AGENTS.get(skill_name, [])
    results = {}

    for agent in agents:
        prompt_file = PROMPTS_DIR / f"{agent}.txt"
        if not prompt_file.exists():
            results[agent] = ["PROMPT FILE MISSING"]
            continue

        prompt_text = prompt_file.read_text(encoding="utf-8")
        missing = []

        if skill_name == "humanizer":
            # Check that banned words are present
            sample_words = ["additionally", "bolstered", "delve", "leverage", "paradigm", "synergy"]
            for word in sample_words:
                if word not in prompt_text.lower():
                    missing.append(f"banned word '{word}' not in prompt")

        elif skill_name == "visualizer":
            # Check palette colors
            palette_colors = ["#2563EB", "#10B981", "#F59E0B", "#EF4444"]
            for color in palette_colors:
                if color not in prompt_text:
                    missing.append(f"palette color {color} not in prompt")

        elif skill_name == "spec":
            # Check article types mentioned
            for atype in ["ticker", "howto", "scenario", "earnings"]:
                if atype not in prompt_text.lower():
                    missing.append(f"article type '{atype}' not in prompt")

        results[agent] = missing if missing else ["OK"]

    return results


def print_skill_status():
    """Print the status of all skills and their connections."""
    print("=" * 60)
    print("  SKILL STATUS")
    print("=" * 60)

    for name, path in SKILL_FILES.items():
        exists = path.exists()
        size = path.stat().st_size if exists else 0
        print(f"\n  {name}: {'OK' if exists else 'MISSING'} ({size:,} bytes)")
        print(f"    File: {path.name}")

        agents = SKILL_TO_AGENTS.get(name, [])
        print(f"    Feeds agents: {', '.join(agents)}")

        checks = SKILL_TO_CHECKS.get(name, [])
        if checks:
            print(f"    Feeds checks: {', '.join(checks)}")

        if exists:
            sync = validate_skill_prompt_sync(name)
            for agent, issues in sync.items():
                status = "OK" if issues == ["OK"] else f"ISSUES: {', '.join(issues[:3])}"
                print(f"    -> {agent}: {status}")

    print()


if __name__ == "__main__":
    print_skill_status()

    print("\nBanned words sample:", get_banned_words()[:10])
    print("Banned phrases sample:", get_banned_phrases()[:5])
    print("Banned transitions sample:", get_banned_transitions()[:5])
    print("Viz colors:", get_viz_color_palette())
    print("Viz types:", get_viz_types())
