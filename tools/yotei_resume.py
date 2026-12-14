import argparse
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path


def roadmap_tasks(roadmap):
    sections = re.split(r"^## Milestones[ \t]*$", roadmap, flags=re.MULTILINE)
    if len(sections) != 2:
        raise ValueError("Expected one Milestones section in YOTEI.md.")
    tasks = {}
    for line in sections[1].splitlines():
        if line.startswith("## "):
            break
        if not line.strip():
            continue
        match = re.fullmatch(r"- \[([ xX])\] \*\*(GPU-[0-9]{3,}) · (\S.*?)\*\* (\S.*)", line)
        if not match:
            raise ValueError(f"Malformed milestone in YOTEI.md: {line}")
        mark, key, title, check = match.groups()
        if key in tasks:
            raise ValueError(f"Duplicate milestone {key}.")
        tasks[key] = (mark == " ", f"{title} {check}")
    if not tasks:
        raise ValueError("Empty milestone list.")
    return tasks


def resume_yotei(roadmap, state):
    tasks = roadmap_tasks(roadmap)
    pending = {key: text for key, (open_task, text) in tasks.items() if open_task}
    lines = [line for line in state.splitlines() if line.strip()]
    heading = lines[0] if lines else ""
    if not pending:
        if heading != "# Complete":
            raise ValueError("All milestones are checked. Verify completion and use # Complete.")
        expected = ["Progress", "Verified"]
        acceptance = ""
    else:
        match = re.fullmatch(r"# (GPU-[0-9]{3,}) · (Ready|Running|Blocked|In review)", heading)
        if not match or match[1] not in pending:
            raise ValueError(f"Reconcile STATE.md with YOTEI.md. Open milestones: {', '.join(pending) or 'none'}.")
        expected = ["Progress", "Verified", "Blockers", "## Handoff", "Next action", "Watch for"]
        acceptance = f"\n\nAcceptance for {match[1]} · {pending[match[1]]}"
    if len(lines) != len(expected) + 1:
        raise ValueError("Incomplete or unexpected handoff fields. Check the state format in YOTEI.md.")
    for field, line in zip(expected, lines[1:]):
        if field == "## Handoff":
            if line != field:
                raise ValueError("Missing Handoff section.")
        elif not line.startswith(f"**{field}** — ") or not line.split(" — ", 1)[1].strip():
            raise ValueError(f"Missing or empty {field} in STATE.md.")
    return state.rstrip() + acceptance


def checkpoint_token(*texts):
    return hashlib.sha256("\0".join(texts).encode()).hexdigest()[:20]


def checkpoint(docs, draft=None, expected=None):
    memory = docs / "yotei"
    path = memory / "STATE.md"
    temporary = path.with_suffix(".md.tmp")
    files = (path, docs / "YOTEI.md", memory / "FINDINGS.md", memory / "DECISIONS.md")
    current, *context = [p.read_text(encoding="utf-8") for p in files]
    version = checkpoint_token(current, *context)
    if draft is None:
        print(f"Checkpoint version {version}", flush=True)
        if temporary.exists():
            raise ValueError("STATE.md.tmp exists. Check for an active writer or interrupted save before recovery.")
    elif expected != version:
        raise ValueError("Checkpoint changed. Reconcile the latest state and evidence with your draft.")
    source = current if draft is None else draft.read_text(encoding="utf-8")
    if any(re.search(r"^(<<<<<<<|=======|>>>>>>>)", text, re.MULTILINE) for text in [source, *context]):
        raise ValueError("Resolve merge conflicts in the project memory first.")
    if any(not text.strip() for text in context):
        raise ValueError("Restore the empty project document before saving.")
    body = re.sub(r"\n<!-- checkpoint [0-9a-f]{20} -->\s*\Z", "", source).rstrip()
    report = resume_yotei(context[0], body)
    saved = f"{body}\n\n<!-- checkpoint {checkpoint_token(body, *context)} -->\n"
    if draft is None:
        if saved != current:
            raise ValueError("Handoff or project evidence changed. Review the diff and refresh the checkpoint.")
        return report
    with temporary.open("x", encoding="utf-8", newline="\n") as output:
        output.write(saved)
        output.flush()
        os.fsync(output.fileno())
    if [p.read_text(encoding="utf-8") for p in files] != [current, *context]:
        raise ValueError("Project memory changed during save. Recover your draft from STATE.md.tmp.")
    temporary.replace(path)
    return report


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Resume or save a Yōtei handoff.")
    parser.add_argument("--save", type=Path, metavar="DRAFT", help="Validate and atomically replace STATE.md from a draft")
    parser.add_argument("--expect", metavar="VERSION", help="Checkpoint version shown at resume")
    args = parser.parse_args()
    if (args.save is None) != (args.expect is None):
        parser.error("Use --save and --expect together.")
    root = Path(__file__).resolve().parents[1]
    try:
        subprocess.run(["git", "--no-optional-locks", "status", "--short", "--branch"], cwd=root, check=True)
        subprocess.run(["git", "log", "-3", "--oneline"], cwd=root, check=True)
        last = subprocess.check_output(["git", "log", "-1", "--format=%H", "--", "docs/dev/yotei/STATE.md"],
                                       cwd=root, text=True).strip()
        if last and last != subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip():
            print(f"Commits since the handoff. Review git diff {last[:12]}..HEAD before continuing.")
        print(checkpoint(root / "docs/dev", args.save, args.expect))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(str(error))
