"""Expanded 20-item Commodity universe & proxy mapping for V4.9."""
from typing import Any, Dict, List, Tuple

# (yf_ticker, kind, default_ltp, sector, tier, lot_size, beta, feed_mode)
COMMODITY_ITEMS: List[Dict[str, Any]] = [
    {"symbol": "GOLD MCX", "yf": "GC=F", "kind": "gold10", "ltp": 78420.0, "sector": "BULLION", "tier": "LOW", "lot_size": 1, "beta": 0.65, "proxy": True},
    {"symbol": "GOLDM MCX", "yf": "GC=F", "kind": "gold10", "ltp": 78420.0, "sector": "BULLION", "tier": "LOW", "lot_size": 1, "beta": 0.65, "proxy": True},
    {"symbol": "GOLDPETAL MCX", "yf": "GC=F", "kind": "gold", "ltp": 7842.0, "sector": "BULLION", "tier": "LOW", "lot_size": 1, "beta": 0.65, "proxy": True},
    {"symbol": "GOLDGUINEA MCX", "yf": "GC=F", "kind": "gold8", "ltp": 62736.0, "sector": "BULLION", "tier": "LOW", "lot_size": 1, "beta": 0.65, "proxy": True},
    {"symbol": "SILVER MCX", "yf": "SI=F", "kind": "silver_kg", "ltp": 92500.0, "sector": "BULLION", "tier": "MID", "lot_size": 1, "beta": 0.95, "proxy": True},
    {"symbol": "SILVERM MCX", "yf": "SI=F", "kind": "silver_kg", "ltp": 92500.0, "sector": "BULLION", "tier": "MID", "lot_size": 1, "beta": 0.95, "proxy": True},
    {"symbol": "SILVERMIC MCX", "yf": "SI=F", "kind": "silver_100g", "ltp": 9250.0, "sector": "BULLION", "tier": "MID", "lot_size": 1, "beta": 0.95, "proxy": True},
    {"symbol": "CRUDEOIL MCX", "yf": "CL=F", "kind": "crude", "ltp": 5865.0, "sector": "ENERGY", "tier": "HIGH", "lot_size": 10, "beta": 1.15, "proxy": True},
    {"symbol": "CRUDEOILM MCX", "yf": "CL=F", "kind": "crude", "ltp": 5865.0, "sector": "ENERGY", "tier": "HIGH", "lot_size": 10, "beta": 1.15, "proxy": True},
    {"symbol": "NATGAS MCX", "yf": "NG=F", "kind": "natgas", "ltp": 245.0, "sector": "ENERGY", "tier": "HIGH", "lot_size": 100, "beta": 1.45, "proxy": True},
    {"symbol": "NATGASM MCX", "yf": "NG=F", "kind": "natgas", "ltp": 245.0, "sector": "ENERGY", "tier": "HIGH", "lot_size": 100, "beta": 1.45, "proxy": True},
    {"symbol": "COPPER MCX", "yf": "HG=F", "kind": "copper_kg", "ltp": 835.0, "sector": "METALS", "tier": "MID", "lot_size": 10, "beta": 1.10, "proxy": True},
    {"symbol": "COPPERM MCX", "yf": "HG=F", "kind": "copper_kg", "ltp": 835.0, "sector": "METALS", "tier": "MID", "lot_size": 10, "beta": 1.10, "proxy": True},
    {"symbol": "ALUMINIUM MCX", "yf": "ALI=F", "kind": "alum_kg", "ltp": 242.0, "sector": "METALS", "tier": "MID", "lot_size": 10, "beta": 1.02, "proxy": True},
    {"symbol": "ALUMINI MCX", "yf": "ALI=F", "kind": "alum_kg", "ltp": 242.0, "sector": "METALS", "tier": "MID", "lot_size": 10, "beta": 1.02, "proxy": True},
    {"symbol": "ZINC MCX", "yf": "ZN=F", "kind": "zinc_kg", "ltp": 284.0, "sector": "METALS", "tier": "MID", "lot_size": 10, "beta": 1.05, "proxy": True},
    {"symbol": "ZINCMINI MCX", "yf": "ZN=F", "kind": "zinc_kg", "ltp": 284.0, "sector": "METALS", "tier": "MID", "lot_size": 10, "beta": 1.05, "proxy": True},
    {"symbol": "LEAD MCX", "yf": "PB=F", "kind": "lead_kg", "ltp": 182.0, "sector": "METALS", "tier": "LOW", "lot_size": 10, "beta": 0.90, "proxy": True},
    {"symbol": "LEADMINI MCX", "yf": "PB=F", "kind": "lead_kg", "ltp": 182.0, "sector": "METALS", "tier": "LOW", "lot_size": 10, "beta": 0.90, "proxy": True},
    {"symbol": "NICKEL MCX", "yf": "NI=F", "kind": "nickel_kg", "ltp": 1380.0, "sector": "METALS", "tier": "HIGH", "lot_size": 10, "beta": 1.25, "proxy": True},
]

COMMODITY_PROXIES: Dict[str, Tuple[str, str]] = {
    item["symbol"]: (item["yf"], item["kind"]) for item in COMMODITY_ITEMS
}
