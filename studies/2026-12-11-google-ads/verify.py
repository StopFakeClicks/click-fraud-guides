"""Reproduce the two IP-based measures from published aggregate counts."""
import csv
from pathlib import Path

# (site and IP pairs, visits), grouped by visits per pair
groups = [(12423, 12423), (1057, 2114), (312, 1015), (81, 502)]
total = sum(visits for pairs, visits in groups)
recurrent = sum(visits for pairs, visits in groups[1:])
first = sum(pairs for pairs, visits in groups[1:])
later = sum(visits - pairs for pairs, visits in groups)

with Path(__file__).with_name("google-ads-clicks-2026-12-11.csv").open() as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 12
counts = {}
for row in rows:
    assert int(row["total_clicks"]) == total
    count = int(row["clicks"])
    assert 0 <= count <= total
    assert row["share_percent"] == f"{100 * count / total:.3f}"
    counts[row["measure"]] = count

assert len(counts) == len(rows)
assert counts["same_site_ip_2plus"] == recurrent
assert counts["first_visit_in_recurrent_site_ip_pairs"] == first
assert counts["subsequent_visits_same_site_ip"] == later == recurrent - first
print(f"Including first visits: {recurrent}/{total} ({100 * recurrent / total:.1f}%)")
print(f"After the first visit: {later}/{total} ({100 * later / total:.1f}%)")
