#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rot_check.py -- doc/data consistency check (domain-agnostic).

Runs deterministic consistency checks over the repository it sits in and
reports findings in three buckets. It is a gate companion (on-demand,
per the change loop); it does not adjudicate prose. See
docs/decisions/README.md for the documentation & decision model.

Stdlib only. Targets broad Python 3.x compatibility (no f-strings, no
third-party imports). Exit non-zero ONLY on DETERMINISTIC failures;
known-open and human-judgement findings never fail the gate. The bare
word "clean" is never printed -- success reads "deterministic=OK".
"""

import os
import re
import sys

# Repo root = parent of the tools/ directory this file lives in.
TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(TOOLS_DIR)

DECISIONS_DIR = os.path.join(REPO_ROOT, "docs", "decisions")
DECISIONS_INDEX = os.path.join(DECISIONS_DIR, "README.md")
REVIEW_PENDING_DIR = os.path.join(REPO_ROOT, "docs", "review-pending")

# An ADR file name: NNNN-something.md (4+ digits, zero-padded prefix).
ADR_FILE_RE = re.compile(r"^(\d+)-.+\.md$")
# An index entry: a markdown link whose target is an ADR file, e.g.
#   - [0001](0001-layered-doc-and-decision-model.md) -- ...
INDEX_LINK_RE = re.compile(r"\]\(\s*([^)\s]+\.md)\s*\)")
# Status line inside an ADR body.
STATUS_RE = re.compile(r"^\s*Status\s*:\s*(.+?)\s*$", re.IGNORECASE | re.MULTILINE)
# Markers that flag an index entry as explicitly parked / acknowledged.
KNOWN_OPEN_MARKERS = ("superseded", "deprecated", "withdrawn", "parked")
# Required draft header substring for anything in review-pending/.
DRAFT_HEADER = "DRAFT — NOT ACCEPTED"
DRAFT_HEADER_ASCII = "DRAFT -- NOT ACCEPTED"


def read_text(path):
    f = open(path, "rb")
    try:
        raw = f.read()
    finally:
        f.close()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("latin-1")


def rel(path):
    return os.path.relpath(path, REPO_ROOT)


def main():
    deterministic = []   # machine-decidable failures
    known_open = []      # explicitly parked / acknowledged
    human = []           # surfaced, cannot be auto-decided

    if not os.path.isdir(DECISIONS_DIR):
        deterministic.append(
            "missing decisions directory: " + rel(DECISIONS_DIR))

    # Gather ADR files on disk.
    adr_files = {}        # number(str) -> filename
    adr_numbers = {}      # int -> [filenames] (collision detection)
    if os.path.isdir(DECISIONS_DIR):
        for name in sorted(os.listdir(DECISIONS_DIR)):
            if name == "README.md":
                continue
            m = ADR_FILE_RE.match(name)
            if not m:
                continue
            prefix = m.group(1)
            adr_files[name] = prefix
            # Check (2): zero-padded, width-consistent prefix.
            if len(prefix) < 4:
                deterministic.append(
                    "ADR number prefix not zero-padded to >=4 digits: "
                    + name)
            num = int(prefix)
            adr_numbers.setdefault(num, []).append(name)

    # Check (2 cont.): unique number prefix.
    for num in sorted(adr_numbers):
        files = adr_numbers[num]
        if len(files) > 1:
            deterministic.append(
                "duplicate ADR number %04d used by: %s"
                % (num, ", ".join(sorted(files))))

    # Parse the index.
    index_targets = []        # filenames linked from the index
    index_line_for = {}       # filename -> raw index line
    if os.path.isfile(DECISIONS_INDEX):
        index_text = read_text(DECISIONS_INDEX)
        in_index = False
        for line in index_text.splitlines():
            if line.strip().lower().startswith("## index"):
                in_index = True
                continue
            if in_index and line.startswith("## "):
                in_index = False
            if not in_index:
                continue
            for lm in INDEX_LINK_RE.finditer(line):
                target = os.path.basename(lm.group(1))
                if ADR_FILE_RE.match(target):
                    index_targets.append(target)
                    index_line_for[target] = line.strip()
    else:
        deterministic.append("missing decisions index: " + rel(DECISIONS_INDEX))
        index_text = ""

    # Check (1a): every ADR file on disk is listed in the index.
    listed = set(index_targets)
    for name in sorted(adr_files):
        if name not in listed:
            deterministic.append(
                "ADR file not listed in decisions index: " + name)

    # Check (1b): every index entry resolves to a real file.
    for target in index_targets:
        if not os.path.isfile(os.path.join(DECISIONS_DIR, target)):
            deterministic.append(
                "index entry has no matching ADR file: " + target)

    # Check (3): each ADR has a Status: line; surface status reconciliation.
    for name in sorted(adr_files):
        path = os.path.join(DECISIONS_DIR, name)
        body = read_text(path)
        sm = STATUS_RE.search(body)
        if not sm:
            deterministic.append("ADR missing a Status: line: " + name)
            continue
        status_val = sm.group(1)
        status_low = status_val.lower()
        idx_line = index_line_for.get(name, "")
        idx_low = idx_line.lower()
        # Known-open: explicitly parked in the body or the index.
        parked = False
        for marker in KNOWN_OPEN_MARKERS:
            if marker in status_low or marker in idx_low:
                known_open.append(
                    "%s parked/acknowledged (marker '%s'): status=%r"
                    % (name, marker, status_val.strip()))
                parked = True
                break
        if parked:
            continue
        # Human-judgement: body says Accepted but the index line carries
        # no status note for a human to reconcile against (ADR-0001:
        # index carries live status, bodies stay frozen).
        if "accepted" in status_low:
            note_tokens = ("status", "accepted", "superseded",
                           "deprecated", "withdrawn", "parked")
            if name in index_line_for and not any(
                    t in idx_low for t in note_tokens):
                human.append(
                    "%s body Status is Accepted but index entry carries "
                    "no status note -- reconcile by hand" % name)

    # Check (5): numbering gap report (human-judgement, not a failure --
    # a gap may be intentional, e.g. a withdrawn-before-write number).
    if adr_numbers:
        nums = sorted(adr_numbers)
        full = set(range(nums[0], nums[-1] + 1))
        missing = sorted(full - set(nums))
        if missing:
            human.append(
                "ADR numbering gaps (verify intentional): "
                + ", ".join("%04d" % n for n in missing))

    # Check (4): every file under review-pending/ (except its README)
    # carries the DRAFT -- NOT ACCEPTED header.
    if os.path.isdir(REVIEW_PENDING_DIR):
        for root, _dirs, names in os.walk(REVIEW_PENDING_DIR):
            for fn in sorted(names):
                if fn == "README.md":
                    continue
                fpath = os.path.join(root, fn)
                try:
                    txt = read_text(fpath)
                except (IOError, OSError):
                    human.append(
                        "review-pending file unreadable: " + rel(fpath))
                    continue
                head = txt[:600]
                if DRAFT_HEADER not in head and DRAFT_HEADER_ASCII not in head:
                    deterministic.append(
                        "review-pending draft lacks 'DRAFT -- NOT "
                        "ACCEPTED' header: " + rel(fpath))

    # Report.
    def emit(title, items):
        print(title + " (" + str(len(items)) + ")")
        for it in items:
            print("  - " + it)

    print("rot_check :: " + REPO_ROOT)
    print("")
    emit("DETERMINISTIC", deterministic)
    emit("KNOWN-OPEN", known_open)
    emit("HUMAN-JUDGEMENT", human)
    print("")

    if deterministic:
        det = "FAIL(" + str(len(deterministic)) + ")"
    else:
        det = "OK"
    print("summary: deterministic=%s | known-open=%d | human-judgement=%d"
          % (det, len(known_open), len(human)))

    return 1 if deterministic else 0


if __name__ == "__main__":
    sys.exit(main())
