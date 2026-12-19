"""Build US federal government receipts, outlays and deficit by month since October 2013 from the Monthly Treasury
Statement (MTS) table 1, via the Treasury Fiscal Data API:
https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/mts/mts_table_1
Each statement repeats the months of the current and previous fiscal year; the latest statement's figure is kept.
Writes data/deficit-monthly.csv (millions of US dollars). Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/mts/mts_table_1?page%5Bsize%5D=10000&page%5Bnumber%5D={}"
MONTHS = ["October", "November", "December", "January", "February", "March", "April", "May", "June", "July", "August", "September"]


def fetch():
    rows, page = [], 1
    while True:
        d = json.loads(urllib.request.urlopen(urllib.request.Request(URL.format(page), headers={"User-Agent": UA}), timeout=120).read())
        rows += d["data"]
        if page >= d["meta"]["total-pages"]:
            return rows
        page += 1


def millions(v):
    return f"{float(v) / 1e6:.0f}"


def main():
    rows = fetch()
    labels = {r["classification_id"]: r["classification_desc"] for r in rows}
    best = {}
    for r in rows:
        if r["record_type_cd"] != "MTH" or r["classification_desc"] not in MONTHS:
            continue
        fy_label = labels.get(r["parent_id"], "")
        assert fy_label.startswith("FY "), (r["parent_id"], fy_label)
        fy = int(fy_label[3:])
        m = MONTHS.index(r["classification_desc"])
        key = (fy, m)
        if key not in best or r["record_date"] > best[key]["record_date"]:
            best[key] = r
    out = []
    for (fy, m), r in sorted(best.items()):
        cal_year, cal_month = (fy - 1, m + 10) if m < 3 else (fy, m - 2)
        out.append([f"{cal_year}-{cal_month:02d}", fy, millions(r["current_month_gross_rcpt_amt"]),
                    millions(r["current_month_gross_outly_amt"]), millions(r["current_month_dfct_sur_amt"])])
    assert out[0][0] == "2013-10" and len(out) > 140, (out[:1], len(out))
    months = [o[0] for o in out]
    assert len(set(months)) == len(months)
    with open(ROOT / "data" / "deficit-monthly.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "fiscal_year", "receipts", "outlays", "deficit"])
        w.writerows(out)
    print(f"{len(out)} months, {out[0][0]} to {out[-1][0]}")


if __name__ == "__main__":
    main()
