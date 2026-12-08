"""Universe ingest for the quant screen: instruments, markets, screener KPIs
for all instruments, and recent prices (for liquidity). Every response is
saved as a raw snapshot (append-only) and loaded into DuckDB."""

from __future__ import annotations

import datetime as dt
from pathlib import Path

from src.ingest.borsdata_client import BorsdataClient
from src.ingest.store import Store, save_raw

BATCH = 50  # stockprices instList limit


def select_universe(instruments: list[dict], cfg: dict) -> list[dict]:
    u = cfg["universe"]
    return [i for i in instruments
            if i.get("countryId") == u["country_id"] and i.get("instrument") == u["instrument_type"]
            and i.get("marketId") not in set(u.get("exclude_market_ids", []))]


def ingest_universe(store: Store, client: BorsdataClient, cfg: dict, now: dt.datetime, raw_root: Path) -> dict:
    today = now.date()

    def fetch(endpoint: str, name: str, params: dict | None = None, **path):
        payload = client.get(endpoint, params, **path)
        save_raw(raw_root, endpoint, name, payload, client.request_path(endpoint, params, **path), now)
        return payload

    instruments = fetch("instruments", "all")["instruments"]
    markets = {m["id"]: m["name"] for m in fetch("markets", "all")["markets"]}
    universe = select_universe(instruments, cfg)
    store.add_universe(universe, markets, today, now)
    ids = {i["insId"] for i in universe}

    kpis: dict[str, dict[int, float | None]] = {}
    for k in [*cfg["components"], *cfg.get("context_kpis", [])]:
        payload = fetch("kpi_screener", f"{k['kpi_id']}_{k['calc_group']}_{k['calc']}",
                        kpi_id=k["kpi_id"], calc_group=k["calc_group"], calc=k["calc"])
        rows = [r for r in payload.get("values", []) if r.get("i") in ids]
        store.add_kpi_screen(k["kpi_id"], k["calc_group"], k["calc"], rows, today, now)
        kpis[k["name"]] = {r["i"]: r.get("n") for r in rows}

    window = cfg["liquidity"]["window_trading_days"]
    start = (today - dt.timedelta(days=int(window * 7 / 5) + 14)).isoformat()
    prices: dict[int, list[dict]] = {}
    id_list = sorted(ids)
    for n in range(0, len(id_list), BATCH):
        chunk = id_list[n:n + BATCH]
        payload = fetch("stock_prices_array", f"batch{n // BATCH:03d}", {"instList": ",".join(map(str, chunk)),
                                                                         "from": start})
        for item in payload.get("stockPricesArrayList", []):
            rows = item.get("stockPricesList") or []
            prices[item["instrument"]] = rows
            store.add_prices(item["instrument"], rows, today, now)
    return {"universe": universe, "markets": markets, "kpis": kpis, "prices": prices}
