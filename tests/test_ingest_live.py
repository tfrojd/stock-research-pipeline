"""ingest_live against a mock transport that mirrors the response shapes the
live API returned for HACK (insId 2585) on 2026-11-18."""

import datetime as dt
import json

import httpx

from src.ingest import borsdata as ingest
from src.ingest.borsdata_client import BorsdataClient
from src.ingest.store import Store

KEY = "test-key-123"
NOW = dt.datetime(2026, 11, 18, 13, 20, 39)
REPORT = {
    "year": 2026, "period": 3, "currency": "EUR", "report_Date": "2026-11-03T00:00:00",
    "revenues": 659.1, "profit_To_Equity_Holders": 518.1, "earnings_Per_Share": 1.81,
    "number_Of_Shares": 289.196, "total_Assets": 2340.2, "total_Equity": 1983.4,
    "cash_And_Equivalents": 1681.0, "net_Debt": -1618.1,
}
RESPONSES = {
    "/v1/instruments": {"instruments": [{"insId": 2585, "ticker": "HACK", "name": "Hacksaw"},
                                        {"insId": 1, "ticker": "OTHER"}]},
    "/v1/instruments/kpis/metadata": {"kpiHistoryMetadatas": [
        {"kpiId": 2, "nameSv": "P/E", "nameEn": "P/E", "format": None, "isString": False}]},
    "/v1/instruments/2585/reports/year": {"instrument": 2585, "reports": [REPORT]},
    "/v1/instruments/2585/reports/r12": {"instrument": 2585, "reports": [REPORT]},
    "/v1/instruments/2585/reports/quarter": {"instrument": 2585, "reports": [REPORT]},
    "/v1/instruments/2585/stockprices": {"instrument": 2585, "stockPricesList": [
        {"d": "2026-11-17", "o": 57.0, "h": 58.0, "l": 56.5, "c": 57.7, "v": 1000}]},
    "/v1/instruments/stocksplits": {"stockSplitList": [
        {"instrumentId": 1350, "splitType": "RS", "ratio": "1:10", "splitDate": "2025-11-25T00:00:00"}]},
    "/v1/instruments/report/calendar": {"list": [{"insId": 2585, "values": [
        {"releaseDate": "2027-02-17T00:00:00", "reportType": "Q4"}]}]},
    "/v1/holdings/insider": {"list": [{"insId": 2585, "values": [
        {"misc": True, "ownerName": "x", "shares": -100, "transactionType": 22,
         "transactionDate": "2025-06-24T00:00:00"}]}]},
}


def test_ingest_live_uses_confirmed_paths_and_keys(tmp_path, monkeypatch):
    seen = []

    def handler(req: httpx.Request) -> httpx.Response:
        seen.append(req.url.path)
        assert req.url.params["authKey"] == KEY
        return httpx.Response(200, json=RESPONSES[req.url.path])

    monkeypatch.setattr(ingest, "RAW_ROOT", tmp_path)
    store = Store()
    client = BorsdataClient(KEY, transport=httpx.MockTransport(handler), sleep=lambda s: None)
    ins_id, ticker = ingest.ingest_live(store, client, "hack", NOW)

    assert (ins_id, ticker) == (2585, "HACK")
    assert set(seen) == set(RESPONSES)
    count = lambda t: store.con.execute(f"SELECT count(*) FROM {t}").fetchone()[0]
    assert count("reports") == 3 and count("prices") == 1 and count("kpi_map") == 1
    assert count("report_calendar") == 1 and count("insider_holdings") == 1
    assert count("splits") == 0  # other instruments' splits are filtered out
    row = store.con.execute(
        "SELECT total_assets, total_equity, cash_and_equivalents, number_of_shares "
        "FROM reports WHERE report_type = 'quarter'").fetchone()
    assert row == (2340.2, 1983.4, 1681.0, 289.196)

    # Raw report files are named by report type and carry no key.
    files = sorted(p.name for p in (tmp_path / "borsdata" / "2026-11-18" / "reports").iterdir())
    assert files == ["2585_quarter_132039.json", "2585_r12_132039.json", "2585_year_132039.json"]
    for p in (tmp_path / "borsdata").rglob("*.json"):
        assert KEY not in p.read_text()
        assert "authKey" not in json.loads(p.read_text())["meta"]["request"]
