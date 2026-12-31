#!/usr/bin/env python3
"""Tests that the scripts stop with a clear error on bad input, and read odd file names.
Run: python3 scripts/test_scripts.py (needs ffmpeg)
"""
import csv
import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVENTS = ROOT / "skills/launch/launch-timeline/scripts/events.py"


def load(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class EventsTable(unittest.TestCase):
    """events.py with a table of one event."""

    def run_table(self, *command, drop=None, **values):
        columns = [c for c in load(EVENTS).COLS if c != drop]
        row = {"id": "fest", "name": "Fest", "organizer": "Valve", "type": "Valve themed fest", "start": "2027-05-03",
               "end": "2027-05-10", "source": "https://example.com", "checked": "2027-01-01", **values}
        with tempfile.TemporaryDirectory() as tmp:
            table = Path(tmp) / "events.csv"
            with open(table, "w", newline="", encoding="utf-8") as fh:
                w = csv.DictWriter(fh, columns, extrasaction="ignore", restval="")
                w.writeheader()
                w.writerow(row)
            args = list(command)
            if args[0] == "find":
                args += ["--status", "demo", "--launch", "2027-09-15", "--today", "2027-01-01", "--out-dir", tmp]
            return subprocess.run([sys.executable, str(EVENTS), *args, "--table", str(table)], capture_output=True, text=True)

    def test_good_table(self):
        for command in ("find", "validate"):
            r = self.run_table(command)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_bad_dates(self):
        cases = [({"end": ""}, "start and end must both have a date"),
                 ({"start": "", "end": "", "usual_month": "13"}, "usual_month must be 1 to 12"),
                 ({"start": "", "end": "", "usual_month": "May"}, "usual_month must be 1 to 12"),
                 ({"deadline": "3 May", "deadline_basis": "valve date"}, "deadline '3 May' is not YYYY-MM-DD")]
        for values, message in cases:
            for command in ("find", "validate"):
                with self.subTest(command=command, values=values):
                    r = self.run_table(command, **values)
                    self.assertEqual(r.returncode, 1)
                    self.assertIn(f"line 2 (fest): {message}", r.stdout + r.stderr)
                    self.assertNotIn("Traceback", r.stderr)

    def test_missing_column(self):
        r = self.run_table("find", drop="regions")
        self.assertEqual(r.returncode, 1)
        self.assertIn("has no column regions", r.stderr)


class BuildScripts(unittest.TestCase):
    def test_link_outside_the_repository(self):
        mod = load("scripts/build_directory_plugin.py")
        skill = ROOT / "skills/launch/launch-timeline"
        with self.assertRaisesRegex(SystemExit, r"launch-timeline/SKILL\.md: the link '\.\./\.\./\.\./\.\./x\.md' points outside"):
            mod.rewrite("[x](../../../../x.md)", skill / "SKILL.md", skill, set())

    def test_unknown_fact(self):
        mod = load("scripts/build_launch_plan.py")
        with self.assertRaisesRegex(SystemExit, "'no_such_fact', which is not in facts.json"):
            mod.fill("{no_such_fact}", {})


class FileNames(unittest.TestCase):
    def test_name_that_starts_with_a_dash(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=s=64x36", "-frames:v", "1", "./-shot.png"], cwd=tmp, check=True)
            for script, call in (("steam-page-review/scripts/check_store_assets.py", "probe_size"), ("press-outreach/scripts/check_press_kit.py", "probe")):
                with self.subTest(script=script):
                    code = f"import runpy; from pathlib import Path; print(runpy.run_path({str(ROOT / 'skills/launch' / script)!r})[{call!r}](Path('-shot.png')))"
                    r = subprocess.run([sys.executable, "-c", code], cwd=tmp, capture_output=True, text=True)
                    self.assertRegex(r.stdout, r"64.*36", r.stderr)


if __name__ == "__main__":
    unittest.main()
