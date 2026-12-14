import re
import subprocess
import sys
from pathlib import Path


def resume_yotei(roadmap, state):
    tasks = re.findall(r"^- \[([ xX])\] \*\*(GPU-\d+)\b(.*)$", roadmap, re.MULTILINE)
    if not tasks or len({key for _, key, _ in tasks}) != len(tasks):
        raise ValueError("Check the milestone list for missing or duplicate IDs.")
    pending = {key: text for mark, key, text in tasks if mark == " "}
    active = state.partition("\n")[0].removeprefix("# ").partition(" · ")[0]
    if active == "Complete" and not pending:
        return state
    if active not in pending:
        raise ValueError(f"Reconcile STATE.md with YOTEI.md. Open milestones: {', '.join(pending) or 'none'}.")
    return f"{state.rstrip()}\n\nAcceptance for **{active}{pending[active]}"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    root = Path(__file__).resolve().parents[1]
    docs = root / "docs/dev"
    try:
        subprocess.run(["git", "status", "--short", "--branch"], cwd=root, check=True)
        subprocess.run(["git", "log", "-3", "--oneline"], cwd=root, check=True)
        print(resume_yotei((docs / "YOTEI.md").read_text(encoding="utf-8"),
                           (docs / "yotei/STATE.md").read_text(encoding="utf-8")))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
