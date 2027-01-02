#!/usr/bin/env python3
"""Puts one theme's README on the profile.

  python scripts/switch_theme.py train    # switch to the train journey profile
  python scripts/switch_theme.py summer   # switch back to the summer profile
  python scripts/switch_theme.py          # re-copy whichever theme is active

Both themes live in themes/<name>/ and are refreshed every 6 hours whichever
one is showing. The active one is remembered in themes/active.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEMES = sorted(p.name for p in (ROOT / "themes").iterdir() if (p / "README.md").exists())
active_file = ROOT / "themes" / "active"
theme = sys.argv[1] if len(sys.argv) > 1 else active_file.read_text().strip()
if theme not in THEMES:
    sys.exit(f"Unknown theme {theme!r}. Choose one of: {', '.join(THEMES)}")
(ROOT / "README.md").write_text((ROOT / "themes" / theme / "README.md").read_text(encoding="utf-8"), encoding="utf-8")
active_file.write_text(theme + "\n")
print("profile now shows the", theme, "theme")
