import datetime as dt
import json

from src.ingest.store import Store, canonical, normalize_report, save_raw

NOW = dt.datetime(2026, 11, 18, 13, 0, 0)


def test_canonical_handles_both_spellings():
    assert canonical("gross_Income") == "gross_income"
    assert canonical("numberOfShares") == "number_of_shares"
    assert canonical("number_Of_Shares") == "number_of_shares"
    assert canonical("net_Debt") == "net_debt"
    assert canonical("somethingElse") is None


def test_normalize_trims_dates():
    n = normalize_report({"year": 2025, "period": 5, "report_End_Date": "2025-12-30T00:00:00"})
    assert n["report_end_date"] == "2025-12-30" and n["revenues"] is None


def test_save_raw_never_overwrites(tmp_path):
    a = save_raw(tmp_path, "reports", "2585", {"x": 1}, "/v1/x", NOW)
    b = save_raw(tmp_path, "reports", "2585", {"x": 2}, "/v1/x", NOW)
    assert a != b and a.exists() and b.exists()
    meta = json.loads(a.read_text())["meta"]
    assert len(meta["sha256"]) == 64 and "authKey" not in meta["request"]


def test_reports_are_append_only_and_latest_view_picks_newest():
    s = Store()
    row = {"year": 2025, "period": 5, "revenues": 100.0, "currency": "SEK"}
    s.add_reports(1, "year", [row], NOW.date(), NOW)
    s.add_reports(1, "year", [{**row, "revenues": 110.0}], NOW.date(), NOW + dt.timedelta(days=1))
    assert s.con.execute("SELECT count(*) FROM reports").fetchone()[0] == 2
    latest = s.latest_reports(1, "year")
    assert len(latest) == 1 and latest[0]["revenues"] == 110.0


def test_empty_inserts_are_fine():
    s = Store()
    assert s.add_prices(1, [], NOW.date(), NOW) == 0
