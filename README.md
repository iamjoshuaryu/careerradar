# CareerRadar v0.1
Personal job discovery dashboard. No paid API or dependencies.

## Local Mac setup
Unzip, open Terminal, `cd` into the extracted careerradar folder, then run `python3 scan.py` and `python3 -m http.server 8000`. Open http://localhost:8000. Run the scanner again to update the feed. Refresh feed reloads the JSON, not the scanner.

## Free cloud setup
Create a GitHub repository, upload the folder contents including .github/workflows/scan.yml, enable Actions and allow workflow write permissions if required. Run Scan jobs manually from Actions. Enable GitHub Pages from the main branch root in Settings > Pages. Scheduled scans run approximately every six hours, subject to GitHub scheduling and quotas. Free public Pages hosting exposes the board list and collected feed publicly; do not commit private data or application history. Browser history is local to each device; export/import to transfer it. Public repositories may have scheduled workflows disabled after inactivity. No deployment has been performed.

## Limitations
Starter board identifiers are candidates, not verified. Edit boards.json to add confirmed ATS slugs. No automatic company discovery yet. Only three ATS providers supported. No salary extraction or strict freshness filter; first seen is not posting date. Full-time / other includes unknown employment types. Scores are keyword heuristics. Failed boards retain stale results and report errors. No email integration. Network access is required to scan. Review provider terms before expanding collection.
