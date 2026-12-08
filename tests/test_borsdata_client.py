import logging

import httpx
import pytest

from src.ingest.borsdata_client import BorsdataClient, BorsdataError, RateLimiter, redact

KEY = "abc123SECRETkey0000000000000000x"


def client_with(handler, **kw):
    return BorsdataClient(KEY, transport=httpx.MockTransport(handler), sleep=lambda s: None, **kw)


def test_redact_removes_key_from_urls_and_text():
    url = f"https://apiservice.borsdata.se/v1/instruments?authKey={KEY}&maxCount=5"
    out = redact(url, KEY)
    assert KEY not in out and "authKey=***" in out and "maxCount=5" in out
    assert KEY not in redact(f"boom {KEY}", KEY)


def test_key_is_sent_but_never_logged(caplog):
    seen = {}

    def handler(request: httpx.Request):
        seen["key"] = request.url.params.get("authKey")
        return httpx.Response(200, json={"instruments": []})

    caplog.set_level(logging.DEBUG)
    with client_with(handler) as c:
        assert c.instruments() == []
    assert seen["key"] == KEY
    assert caplog.records, "expected some log output"
    assert all(KEY not in r.getMessage() for r in caplog.records)


def test_http_error_message_is_redacted():
    def handler(request):
        return httpx.Response(401, text=f"bad key {KEY}")

    with client_with(handler) as c, pytest.raises(BorsdataError) as exc:
        c.instruments()
    assert KEY not in str(exc.value) and "401" in str(exc.value)


def test_retries_on_429_then_succeeds():
    calls = {"n": 0}

    def handler(request):
        calls["n"] += 1
        if calls["n"] < 3:
            return httpx.Response(429, headers={"Retry-After": "0"})
        return httpx.Response(200, json={"reports": [{"year": 2025}]})

    with client_with(handler) as c:
        assert c.reports(2585, "year") == [{"year": 2025}]
    assert calls["n"] == 3


def test_gives_up_after_max_retries():
    with client_with(lambda r: httpx.Response(429), max_retries=2) as c, pytest.raises(BorsdataError):
        c.instruments()


def test_report_path_and_params():
    seen = {}

    def handler(request):
        seen["path"], seen["params"] = request.url.path, dict(request.url.params)
        return httpx.Response(200, json={"reports": []})

    with client_with(handler) as c:
        c.reports(2585, "quarter", max_count=8)
    assert seen["path"] == "/v1/instruments/2585/reports/quarter"
    assert seen["params"]["maxCount"] == "8"


def test_request_path_has_no_key():
    p = BorsdataClient.request_path("reports", {"maxCount": 20}, ins_id=1, report_type="year")
    assert p == "/v1/instruments/1/reports/year?maxCount=20"


def test_missing_key_raises(monkeypatch):
    monkeypatch.delenv("BORSDATA_API_KEY", raising=False)
    with pytest.raises(BorsdataError, match="not set"):
        BorsdataClient(None)


def test_rate_limiter_waits_when_window_full():
    t = {"now": 0.0}
    slept = []

    def sleep(s):
        slept.append(s)
        t["now"] += s

    rl = RateLimiter(max_calls=3, period=10.0, clock=lambda: t["now"], sleep=sleep)
    for _ in range(3):
        rl.wait()
    assert slept == []
    t["now"] = 4.0
    rl.wait()
    assert slept == [pytest.approx(6.0)]


@pytest.mark.live
def test_live_hacksaw_reports():
    """Run with: uv run pytest -m live  (needs .env and network)."""
    from dotenv import load_dotenv

    load_dotenv()
    with BorsdataClient() as c:
        rows = c.reports(2585, "year", max_count=2)
    assert rows and "year" in rows[0]


def test_default_base_url_is_apiservice(monkeypatch):
    monkeypatch.delenv("BORSDATA_BASE_URL", raising=False)
    c = BorsdataClient(KEY)
    assert str(c._http.base_url).startswith("https://apiservice.borsdata.se")


def test_empty_base_url_env_falls_back(monkeypatch):
    monkeypatch.setenv("BORSDATA_BASE_URL", "")
    assert str(BorsdataClient(KEY)._http.base_url).startswith("https://apiservice.borsdata.se")
