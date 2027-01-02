# Repository Integrity Checks

**Purpose:** catch preventable structure, identity, link and asset-state errors using only the Python standard library.

## Run locally

From the repository root:

python scripts/check_repository_integrity.py

A successful run exits with code 0 and prints RESULT: PASS. Blocking errors print file-specific findings and exit non-zero.

## What is checked

1. Canonical prototype topic filenames and WAI IDs are consistent and unique.
2. Each prototype contains the minimum topic blueprint, narration, visual-plan, visual-to-narration map and artwork-brief sections.
3. Required canonical project documents and folders exist.
4. Local Markdown links in active canonical documents and topic blueprints resolve.
5. No candidate/evaluation artwork is stored in the selected assets directory.
6. Published reader pages cannot silently appear before a canonical topic blueprint exists.

## What is not automated

The script does not assess subject-matter accuracy, source quality, beginner comprehension, whether prerequisites are pedagogically sufficient, whether artwork teaches correctly, OCR/spelling inside images, reference fidelity, accessibility by actual users, or author approval beyond recorded metadata. Those require human review and evidence. A passing script is not publication approval.

## Automation

GitHub Actions runs the same command on pushes to main, pull requests and manual workflow dispatch. It requires no third-party Python packages, secrets or write permissions. Fix the source/register/page mismatch rather than weakening a check to obtain a green run.

## Growth policy

As the project matures, extend checks only when the underlying repository convention is stable. Do not enforce a final count of 44 topic files, reader pages or artwork assets while those are still being developed. Update the validator and this guide together when metadata or naming rules change.
