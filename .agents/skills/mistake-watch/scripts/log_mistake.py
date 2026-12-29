"""Record a reusable character review question or append a map incident."""
import argparse
import datetime
import re
import subprocess
import sys
from pathlib import Path

FAB = Path(r"C:\Users\User\Downloads\GPT\CHAT GPT\Fish a Brainrot")
MAP_NOTE = FAB / "18 - Map Building Session and Mistakes (2026-10-10).md"
REVIEW_WRITER = FAB.parent / "_tools" / "append_character_review_question.py"
HEAD = "## Auto-logged mistakes"
GRAPH_PY = r"C:\Users\User\AppData\Roaming\uv\tools\graphifyy\Scripts\python.exe"
SYNC = Path(__file__).with_name("sync_graph.py")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--domain", choices=("map", "character"), required=True)
    p.add_argument("--question")
    p.add_argument("--evidence")
    p.add_argument("--title")
    p.add_argument("--what")
    p.add_argument("--rule")
    p.add_argument("--wait", action="store_true")
    p.add_argument("--no-sync", action="store_true")
    a = p.parse_args()
    if a.domain == "character":
        if not a.question or not a.evidence:
            p.error("Character review requires --question and --evidence. Write a reusable check for the next turn.")
        return subprocess.run(
            [sys.executable, str(REVIEW_WRITER), "--question", a.question, "--evidence", a.evidence]
        ).returncode

    if not all(value and value.strip() for value in (a.title, a.what, a.rule)):
        p.error("Map logging requires --title, --what, and --rule.")
    note = MAP_NOTE
    if not note.is_file():
        p.error(f"Existing map note missing: {note}")
    text = note.read_text(encoding="utf-8-sig")
    n = max([int(x) for x in re.findall(r"\*\*A(\d+) ", text)], default=0) + 1
    if HEAD not in text:
        text = text.rstrip("\n") + "\n\n" + HEAD + "\n"
    entry = f"- **A{n} ({datetime.date.today().isoformat()}) {a.title.strip().rstrip('.')}.** {a.what.strip()} Rule: {a.rule.strip()}\n"
    note.write_text(text.rstrip("\n") + "\n" + entry, encoding="utf-8", newline="\n")
    print(f"logged A{n} in {note.name}")
    if a.no_sync:
        return
    if a.wait:
        r = subprocess.run([GRAPH_PY, str(SYNC)], capture_output=True, text=True)
        print((r.stdout or "")[-1200:], (r.stderr or "")[-400:])
    else:
        subprocess.Popen([GRAPH_PY, str(SYNC)], creationflags=0x00000008 | 0x00000200,
                         stdout=open(SYNC.with_name("sync.log"), "a"), stderr=subprocess.STDOUT, close_fds=True)
        print("graph sync started in background (status: graphify-out/mistake_sync_status.json)")


if __name__ == "__main__":
    raise SystemExit(main())
