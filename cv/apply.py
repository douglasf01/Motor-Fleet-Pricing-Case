#!/usr/bin/env python3
"""Track job applications and the CV sent with each one.

    ./apply.py new "Company" "Role" [--url URL]   create applications/<id>/ with a CV copy
    ./apply.py new "Company" "Role" --lang sv     the same from the Swedish template (main-sv.tex),
                                                  plus a cover letter draft from sv/cover-letter.tex
    ./apply.py build <id>                         build that CV to a PDF
    ./apply.py status <id> <status> [--note TEXT] update the tracker
    ./apply.py list [--all]                       show the tracker (open ones by default)

<id> may be any unique part of the folder name, for example "acme".
"""
import argparse
import csv
import datetime
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APPS = ROOT / "applications"
TRACKER = APPS / "tracker.csv"
FIELDS = ["id", "company", "role", "status", "created", "applied", "updated", "url", "note"]
STATUSES = ["draft", "applied", "interview", "offer", "rejected", "withdrawn"]
CLOSED = {"rejected", "withdrawn"}
PDF_NAME = "CV_Douglas_Fernstedt.pdf"
# Per language: the CV to copy, the cover letter template (if any) and the
# file name the built letter gets. English stays the default.
LANGS = {
    "en": {"main": "main.tex", "letter": None, "letter_pdf": "Cover_Letter_Douglas_Fernstedt.pdf"},
    "sv": {"main": "main-sv.tex", "letter": "sv/cover-letter.tex", "letter_pdf": "Personligt_brev_Douglas_Fernstedt.pdf"},
}

JOB_TEMPLATE = """# {company}: {role}

- Link: {url}
- Deadline:
- Contact:

## Ad

Paste the full ad text here. Ads are often taken down after the deadline.

## What they ask for

Key requirements and keywords from the ad, to check the CV against.

## Log

- {today}: created
"""

# Lets an editor build cv.tex from inside the application folder.
LATEXMKRC = """# Lets an editor (or plain `latexmk -pdf cv.tex`) build from inside this folder.
# cv.cls and the \\input paths are relative to the cv/ root, two levels up.
ensure_path('TEXINPUTS', '../..');
# Keep the PDF that gets sent in step with what the editor shows. The target
# depends on which file was built, so the cover letter never lands on the CV.
use File::Copy ();
my %sent = ('cv' => '{pdf}', 'cover-letter' => '{letter_pdf}');
$success_cmd = 'internal copy_sent %R %D';
sub copy_sent {{
    my ($root, $pdf) = @_;
    File::Copy::copy($pdf, $sent{{$root}}) if exists $sent{{$root}};
    return 0;
}}
"""


def today():
    return datetime.date.today().isoformat()


def slugify(text):
    text = text.lower().translate(str.maketrans("åäöé", "aaoe"))
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def read_rows():
    if not TRACKER.exists():
        return []
    with TRACKER.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_rows(rows):
    APPS.mkdir(exist_ok=True)
    with TRACKER.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def find(rows, key):
    matches = [r for r in rows if key.lower() in r["id"]]
    exact = [r for r in rows if r["id"] == key]
    if exact:
        return exact[0]
    if len(matches) == 1:
        return matches[0]
    if not matches:
        sys.exit(f"No application matches '{key}'. Run ./apply.py list --all")
    sys.exit(f"'{key}' matches several: " + ", ".join(r["id"] for r in matches))


def cmd_new(args):
    rows = read_rows()
    app_id = f"{today()[:7]}-{slugify(args.company)}-{slugify(args.role)}"
    folder = APPS / app_id
    if folder.exists():
        sys.exit(f"{folder.relative_to(ROOT)} already exists")
    folder.mkdir(parents=True)

    lang = LANGS[args.lang]
    cv = (ROOT / lang["main"]).read_text(encoding="utf-8")
    header = (
        f"% CV for {args.company}, {args.role}.\n"
        f"% Comment out or reorder the \\input lines, then: ./apply.py build {app_id}\n"
    )
    cv = header + cv[cv.index("\\documentclass"):]
    (folder / "cv.tex").write_text(cv, encoding="utf-8")
    (folder / "job.md").write_text(
        JOB_TEMPLATE.format(company=args.company, role=args.role, url=args.url, today=today()),
        encoding="utf-8",
    )

    (folder / ".latexmkrc").write_text(
        LATEXMKRC.format(pdf=PDF_NAME, letter_pdf=lang["letter_pdf"]), encoding="utf-8")
    if lang["letter"]:
        letter = (ROOT / lang["letter"]).read_text(encoding="utf-8").replace("<id>", app_id)
        (folder / "cover-letter.tex").write_text(letter, encoding="utf-8")

    rows.append({
        "id": app_id, "company": args.company, "role": args.role, "status": "draft",
        "created": today(), "applied": "", "updated": today(), "url": args.url, "note": "",
    })
    write_rows(rows)
    print(f"Created {folder.relative_to(ROOT)}/")
    print("  cv.tex   tailor this copy of the CV")
    print("  job.md   paste the ad and keep notes here")
    if lang["letter"]:
        print("  cover-letter.tex   fill in the red placeholders")
    print(f"Next: ./apply.py build {app_id}")


def cmd_build(args):
    row = find(read_rows(), args.id)
    folder = APPS / row["id"]
    outdir = ROOT / "build" / "applications" / row["id"]
    result = subprocess.run(
        ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
         f"-outdir={outdir}", str((folder / "cv.tex").relative_to(ROOT))],
        cwd=ROOT, capture_output=True, text=True, errors="replace",
    )
    if result.returncode != 0:
        print(result.stdout[-2000:])
        sys.exit("Build failed")
    target = folder / PDF_NAME
    shutil.copy(outdir / "cv.pdf", target)
    pages = re.findall(r"Output written on .*\((\d+) pages?", result.stdout)
    extra = f" ({pages[-1]} pages)" if pages else ""
    print(f"Built {target.relative_to(ROOT)}{extra}")


def cmd_status(args):
    rows = read_rows()
    row = find(rows, args.id)
    row["status"] = args.status
    row["updated"] = today()
    if args.status == "applied" and not row["applied"]:
        row["applied"] = today()
    if args.note is not None:
        row["note"] = args.note
    write_rows(rows)

    job = APPS / row["id"] / "job.md"
    if job.exists():
        line = f"- {today()}: {args.status}" + (f" ({args.note})" if args.note else "")
        job.write_text(job.read_text(encoding="utf-8").rstrip("\n") + "\n" + line + "\n", encoding="utf-8")
    print(f"{row['id']}: {args.status}")


def cmd_list(args):
    rows = read_rows()
    if not args.all:
        rows = [r for r in rows if r["status"] not in CLOSED]
    if not rows:
        print("No applications yet. Start with: ./apply.py new \"Company\" \"Role\"")
        return
    rows.sort(key=lambda r: (STATUSES.index(r["status"]), r["updated"]))
    cols = ["id", "status", "applied", "updated", "note"]
    widths = {c: max(len(c), *(len(r[c]) for r in rows)) for c in cols}
    print("  ".join(c.upper().ljust(widths[c]) for c in cols))
    for r in rows:
        print("  ".join(r[c].ljust(widths[c]) for c in cols))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("new", help="create a new application")
    p.add_argument("company")
    p.add_argument("role")
    p.add_argument("--url", default="")
    p.add_argument("--lang", choices=sorted(LANGS), default="en", help="language of the CV template (default: en)")
    p.set_defaults(func=cmd_new)

    p = sub.add_parser("build", help="build the CV for an application")
    p.add_argument("id")
    p.set_defaults(func=cmd_build)

    p = sub.add_parser("status", help="update the status of an application")
    p.add_argument("id")
    p.add_argument("status", choices=STATUSES)
    p.add_argument("--note")
    p.set_defaults(func=cmd_status)

    p = sub.add_parser("list", help="show the tracker")
    p.add_argument("--all", action="store_true", help="include rejected and withdrawn")
    p.set_defaults(func=cmd_list)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
