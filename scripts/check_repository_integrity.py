#!/usr/bin/env python3
"""Structural integrity checks for the Working with AI repository."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
ERRORS = []
WARNINGS = []

REQUIRED_PATHS = [
    "README.md",
    "PROJECT.md",
    "KNOWLEDGE_ARCHITECTURE.md",
    "BOOK_DEVELOPMENT_ROADMAP.md",
    "RESEARCH.md",
    "COMPANION_NARRATION_STANDARD.md",
    "VISUAL_PRODUCTION_PLAN.md",
    "VISUAL_REFERENCE_STANDARD.md",
    "VISUAL_ACCEPTANCE_RUBRIC.md",
    "VISUAL_GENERATION_SESSION_KIT.md",
    "topics",
    "templates",
    "assets",
    "pages",
    "pilot",
]

REQUIRED_TOPIC_SECTIONS = [
    "Learner need",
    "Observable learning outcome",
    "Core message",
    "Scope and boundary",
    "Draft narration",
    "Visual teaching plan",
    "Visual-to-narration map",
    "Artwork-brief draft",
]

def fail(message):
    ERRORS.append(message)

def check_required_paths():
    for item in REQUIRED_PATHS:
        if not (ROOT / item).exists():
            fail(f"Missing required path: {item}")

def check_topic_files():
    topic_dir = ROOT / "topics"
    if not topic_dir.exists():
        return
    files = sorted(topic_dir.glob("WAI-*.md"))
    if not files:
        fail("No canonical WAI topic blueprints found.")
        return
    seen = set()
    for path in files:
        match = re.fullmatch(r"(WAI-\d{3})-[a-z0-9-]+\.md", path.name)
        if not match:
            fail(f"{path.relative_to(ROOT)}: filename does not follow WAI-NNN-slug.md")
            continue
        topic_id = match.group(1)
        if topic_id in seen:
            fail(f"Duplicate topic ID: {topic_id}")
        seen.add(topic_id)
        text = path.read_text(encoding="utf-8")
        first_heading = next((line for line in text.splitlines() if line.startswith("# ")), "")
        if not first_heading.startswith(f"# {topic_id} —"):
            fail(f"{path.relative_to(ROOT)}: first heading does not match {topic_id}")
        for section in REQUIRED_TOPIC_SECTIONS:
            if f"### {section}" not in text and f"## {section}" not in text:
                fail(f"{path.relative_to(ROOT)}: missing required section '{section}'")
        if "Prerequisites:" not in text and "Prerequisite:" not in text:
            fail(f"{path.relative_to(ROOT)}: missing prerequisite metadata")

def check_local_links():
    candidates = [ROOT / "README.md", ROOT / "PROJECT.md",
                  ROOT / "KNOWLEDGE_ARCHITECTURE.md",
                  ROOT / "BOOK_DEVELOPMENT_ROADMAP.md",
                  ROOT / "COMPANION_NARRATION_STANDARD.md",
                  ROOT / "VISUAL_PRODUCTION_PLAN.md",
                  ROOT / "VISUAL_REFERENCE_STANDARD.md",
                  ROOT / "VISUAL_ACCEPTANCE_RUBRIC.md",
                  ROOT / "VISUAL_GENERATION_SESSION_KIT.md"]
    candidates.extend(sorted((ROOT / "topics").glob("WAI-*.md")))
    link_pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for path in candidates:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        for target in link_pattern.findall(text):
            target = target.strip().split()[0].strip("<>")
            if not target or target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                fail(f"{path.relative_to(ROOT)}: broken local link -> {target}")

def check_asset_hygiene():
    asset_dir = ROOT / "assets"
    if not asset_dir.exists():
        return
    forbidden = ("candidate", "evaluation", "draft", "rejected")
    for path in asset_dir.rglob("*"):
        if path.is_file() and path.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
            if any(word in path.stem.lower() for word in forbidden):
                fail(f"Unapproved candidate-like file inside assets/: {path.relative_to(ROOT)}")

def check_pages():
    pages_dir = ROOT / "pages"
    topics = set()
    if (ROOT / "topics").exists():
        for topic_file in (ROOT / "topics").glob("WAI-*.md"):
            topic_match = re.match(r"(WAI-\d{3})-", topic_file.name)
            if topic_match:
                topics.add(topic_match.group(1))
    if not pages_dir.exists():
        return
    for path in pages_dir.glob("WAI-*.md"):
        match = re.match(r"(WAI-\d{3})-", path.name)
        if not match:
            fail(f"{path.relative_to(ROOT)}: reader page filename must begin with WAI-NNN-")
            continue
        if match.group(1) not in topics:
            fail(f"{path.relative_to(ROOT)}: no matching canonical topic blueprint")

def main():
    check_required_paths()
    check_topic_files()
    check_local_links()
    check_asset_hygiene()
    check_pages()
    for warning in WARNINGS:
        print(f"WARNING: {warning}")
    for error in ERRORS:
        print(f"ERROR: {error}")
    if ERRORS:
        print(f"RESULT: FAIL ({len(ERRORS)} errors)")
        return 1
    print("RESULT: PASS")
    print("Structural checks do not certify teaching accuracy, learner comprehension or visual quality.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
