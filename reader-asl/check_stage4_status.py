#!/usr/bin/env python3
"""Build or check the Stage 4 per-instruction Reader status table."""

import argparse
import csv
import io
import re
from collections import Counter

from check_samples import READER, READER_PAGE_HEADER, ROOT, require
from inventory import BASELINE, CATALOGS, render_inventory


ROW_FIELDS = ("baseline_commit", "surface", "classification", "mnemonic", "id")
FIELDS = (*ROW_FIELDS, "status", "reconciliation_commit", "reader_file", "review_file")
STATUSES = ("RECONCILED", "DRAFT", "BLOCKED")
REVIEW_HEADER = re.compile(r"^Baseline `([0-9a-f]{40})`\. Reviewed (\d+)/(\d+)\b", re.M)
REVIEW_LIST = re.compile(r"^<!-- Reviewed mnemonics: (.+) -->$", re.M)


def review_membership(rows):
    membership = {}
    for path in sorted((READER / "review" / "stage3").glob("*.md")):
        review_file = path.relative_to(ROOT).as_posix()
        source = path.read_text(encoding="utf-8")
        headers = REVIEW_HEADER.findall(source)
        require(len(headers) == 1 and headers[0][0] == BASELINE,
                f"{review_file}: chapter baseline does not match the inventory")
        lists = REVIEW_LIST.findall(source)
        require(len(lists) == 1, f"{review_file}: expected one reviewed-mnemonics list")
        names = lists[0].split()
        reviewed, total = map(int, headers[0][1:])
        require(reviewed == total == len(names) and names,
                f"{review_file}: chapter count does not match mnemonic coverage")
        surface, _, chapter = path.stem.partition("-")
        for name in names:
            require(name in rows, f"{review_file}: unknown mnemonic {name}")
            require(name not in membership, f"{review_file}: duplicate review coverage for {name}")
            row = rows[name]
            require(surface == row["surface"]
                    and (surface != "scalar" or chapter == row["classification"]),
                    f"{review_file}: {name} belongs to {row['surface']}/{row['classification']}")
            membership[name] = review_file
    require(membership.keys() == rows.keys(),
            f"Missing review coverage for {sorted(rows.keys() - membership.keys())}")
    return membership


def render_status():
    inventory = (READER / "inventory.tsv").read_text(encoding="utf-8")
    expected_inventory, _ = render_inventory()
    require(inventory == expected_inventory, "inventory.tsv differs from the pinned inventory")
    rows = {row["mnemonic"]: row for row in csv.DictReader(io.StringIO(inventory), delimiter="\t")}
    expected = {ROOT / row["reader_file"] for row in rows.values()}
    actual = {path for surface in CATALOGS for path in (READER / surface).rglob("*.md")}
    require(len(expected) == len(rows), "inventory.tsv repeats a Reader page")
    require(actual == expected,
            f"Reader pages: missing {sorted(expected - actual)}, unexpected {sorted(actual - expected)}")
    membership = review_membership(rows)

    counts = {surface: Counter() for surface in CATALOGS}
    output = io.StringIO()
    writer = csv.DictWriter(output, FIELDS, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    for name, row in rows.items():
        path = ROOT / row["reader_file"]
        header = READER_PAGE_HEADER.match(path.read_text(encoding="utf-8"))
        require(header and header.groups()[:2] == (row["id"], BASELINE),
                f"{row['reader_file']}: invalid status or header does not match the inventory")
        status = header[3]
        reconciliation_commit = header[4]
        require(not reconciliation_commit or status == "RECONCILED",
                f"{row['reader_file']}: a follow-up reconciliation commit requires RECONCILED")
        counts[row["surface"]][status] += 1
        writer.writerow({**{field: row[field] for field in ROW_FIELDS}, "status": status,
                         "reader_file": row["reader_file"], "review_file": membership[name],
                         "reconciliation_commit": reconciliation_commit})
    return output.getvalue(), counts, len(set(membership.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    target = READER / "status.tsv"
    try:
        projection, counts, chapters = render_status()
        if args.write:
            target.write_text(projection, encoding="utf-8")
        else:
            require(target.read_text(encoding="utf-8") == projection,
                    "status.tsv differs from the Reader pages and chapter evidence")
    except (OSError, ValueError) as error:
        raise SystemExit(str(error)) from error

    totals = Counter()
    for surface, statuses in counts.items():
        totals.update(statuses)
        print(f"{surface}: " + ", ".join(f"{statuses[status]} {status}" for status in STATUSES))
    print(f"{sum(totals.values())} mnemonics across {chapters} review chapters: "
          + ", ".join(f"{totals[status]} {status}" for status in STATUSES))


if __name__ == "__main__":
    main()
