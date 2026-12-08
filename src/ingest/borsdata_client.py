"""Thin client for the Börsdata REST API.

The API key travels as the `authKey` query parameter, so it would appear in any
logged URL. This module never logs a URL with the key in it: `redact()` strips
it, a logging filter scrubs it from the client, ingest, httpx and httpcore loggers,
and HTTP errors are re-raised with redacted text.

Endpoint paths and response keys were confirmed against the live API on
2026-11-18 (HACK, insId 2585) for instruments, kpi_metadata, reports
(year/r12/quarter), stock_prices, stock_splits, report_calendar and
insider_holdings. The other entries in `ENDPOINTS` are not yet exercised.
"""

from __future__ import annotations

import logging
import os
import re
import time
from collections import deque
from collections.abc import Callable
from typing import Any

import httpx

BASE_URL = "https://apiservice.borsdata.se"  # override with BORSDATA_BASE_URL in .env

ENDPOINTS = {
    "instruments": "/v1/instruments",
    "instruments_global": "/v1/instruments/global",
    "markets": "/v1/markets",
    "sectors": "/v1/sectors",
    "branches": "/v1/branches",
    "countries": "/v1/countries",
    "kpi_metadata": "/v1/instruments/kpis/metadata",
    "report_metadata": "/v1/instruments/reports/metadata",
    "reports": "/v1/instruments/{ins_id}/reports/{report_type}",
    "stock_prices": "/v1/instruments/{ins_id}/stockprices",
    "stock_splits": "/v1/instruments/stocksplits",
    "report_calendar": "/v1/instruments/report/calendar",
    "dividend_calendar": "/v1/instruments/dividend/calendar",
    "insider_holdings": "/v1/holdings/insider",
    "kpi_history": "/v1/instruments/{ins_id}/kpis/{kpi_id}/{report_type}/{price_type}/history",
    # Confirmed live 2026-11-24: one KPI for all instruments, e.g. /kpis/37/last/latest.
    # Not every (calc_group, calc) pair exists per KPI; F-Score needs last/point.
    "kpi_screener": "/v1/instruments/kpis/{kpi_id}/{calc_group}/{calc}",
    # Confirmed live 2026-11-24: prices for up to 50 instruments, instList=1,2,...
    "stock_prices_array": "/v1/instruments/stockprices",
    # Confirmed live 2026-11-25: year/r12/quarter reports for up to 50 instruments
    # (instList, maxYearCount, maxR12QCount, maxQuarterCount); key "reportList".
    "reports_array": "/v1/instruments/reports",
}

REPORT_TYPES = ("year", "r12", "quarter")

log = logging.getLogger(__name__)

_KEY_RE = re.compile(r"(authKey=)[^&\s'\"]+", re.IGNORECASE)


def redact(text: str, key: str | None = None) -> str:
    """Remove the API key from a string (URL, error message, log line)."""
    text = _KEY_RE.sub(r"\1***", text)
    if key:
        text = text.replace(key, "***")
    return text


class RedactingFilter(logging.Filter):
    def __init__(self, key: str | None = None) -> None:
        super().__init__()
        self.key = key

    def filter(self, record: logging.LogRecord) -> bool:
        msg = record.getMessage()
        record.msg = redact(msg, self.key)
        record.args = None
        return True


class BorsdataError(RuntimeError):
    pass


class RateLimiter:
    """Sliding window: at most `max_calls` per `period` seconds."""

    def __init__(
        self,
        max_calls: int = 100,
        period: float = 10.0,
        clock: Callable[[], float] = time.monotonic,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        self.max_calls = max_calls
        self.period = period
        self.clock = clock
        self.sleep = sleep
        self.calls: deque[float] = deque()

    def wait(self) -> None:
        now = self.clock()
        while self.calls and now - self.calls[0] >= self.period:
            self.calls.popleft()
        if len(self.calls) >= self.max_calls:
            delay = self.period - (now - self.calls[0])
            if delay > 0:
                self.sleep(delay)
            now = self.clock()
            while self.calls and now - self.calls[0] >= self.period:
                self.calls.popleft()
        self.calls.append(now)


class BorsdataClient:
    def __init__(
        self,
        api_key: str | None = None,
        *,
        base_url: str | None = None,
        transport: httpx.BaseTransport | None = None,
        rate_limiter: RateLimiter | None = None,
        max_retries: int = 4,
        sleep: Callable[[float], None] = time.sleep,
    ) -> None:
        key = api_key or os.environ.get("BORSDATA_API_KEY", "")
        if not key:
            raise BorsdataError("BORSDATA_API_KEY is not set (put it in .env)")
        self._key = key
        base_url = base_url or os.environ.get("BORSDATA_BASE_URL") or BASE_URL
        self._http = httpx.Client(base_url=base_url, transport=transport, timeout=30.0)
        self._limiter = rate_limiter or RateLimiter(sleep=sleep)
        self._retries = max_retries
        self._sleep = sleep
        self.calls = 0  # HTTP requests made, for the stage logger
        filt = RedactingFilter(key)
        for name in (__name__, "src.ingest.borsdata", "httpx", "httpcore"):
            logging.getLogger(name).addFilter(filt)

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> "BorsdataClient":
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()

    # -- core --------------------------------------------------------------

    def get(self, endpoint: str, params: dict[str, Any] | None = None, **path: Any) -> Any:
        """GET an endpoint by name from ENDPOINTS. Returns parsed JSON."""
        url = ENDPOINTS[endpoint].format(**path)
        query = {k: v for k, v in (params or {}).items() if v is not None}
        query["authKey"] = self._key
        for attempt in range(self._retries + 1):
            self._limiter.wait()
            self.calls += 1
            try:
                resp = self._http.get(url, params=query)
            except httpx.HTTPError as exc:
                raise BorsdataError(redact(f"{endpoint}: {exc}", self._key)) from None
            if resp.status_code == 429 and attempt < self._retries:
                delay = float(resp.headers.get("Retry-After", 2 ** attempt))
                log.warning("rate limited on %s, retrying in %.1fs", endpoint, delay)
                self._sleep(delay)
                continue
            if resp.status_code >= 400:
                raise BorsdataError(
                    redact(f"{endpoint} {url}: HTTP {resp.status_code} {resp.text[:200]}", self._key)
                )
            log.info("GET %s ok", redact(str(resp.request.url), self._key))
            return resp.json()
        raise BorsdataError(f"{endpoint}: still rate limited after {self._retries} retries")

    @staticmethod
    def request_path(endpoint: str, params: dict[str, Any] | None = None, **path: Any) -> str:
        """The request as a key-free string, for provenance records."""
        url = ENDPOINTS[endpoint].format(**path)
        q = "&".join(f"{k}={v}" for k, v in sorted((params or {}).items()) if v is not None)
        return f"{url}?{q}" if q else url

    # -- convenience -------------------------------------------------------

    def instruments(self) -> list[dict]:
        return self.get("instruments")["instruments"]

    def kpi_metadata(self) -> list[dict]:
        return self.get("kpi_metadata")["kpiHistoryMetadatas"]

    def reports(self, ins_id: int, report_type: str, max_count: int = 20) -> list[dict]:
        if report_type not in REPORT_TYPES:
            raise ValueError(report_type)
        data = self.get("reports", {"maxCount": max_count}, ins_id=ins_id, report_type=report_type)
        return data["reports"]

    def stock_prices(self, ins_id: int, date_from: str | None = None, date_to: str | None = None,
                     max_count: int | None = None) -> list[dict]:
        data = self.get("stock_prices", {"from": date_from, "to": date_to, "maxCount": max_count},
                        ins_id=ins_id)
        return data["stockPricesList"]
