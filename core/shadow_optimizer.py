"""Offline Shadow-Learning & Gated Promotion Engine for V4.9.

Evaluates closed-trade attribution by desk & agent, quarantines chronic bleeders
(e.g., AG2_MID_RISK when win rate is below threshold), and proposes a shadow
`desk_settings` update. Never mutates live broker execution automatically.
"""
import json
from pathlib import Path
from typing import Any, Dict, List

from core.attribution import compute_desk_and_agent_trust
from core.config import SHADOW_MIN_PF_IMPROVEMENT, SHADOW_MIN_SAMPLES, SHADOW_QUARANTINE_WIN_RATE

SHADOW_OUT_PATH = Path("data/v49_shadow_proposal.json")

def build_shadow_proposal(trades: List[Dict[str, Any]], current_settings: Dict[str, Any] | None = None) -> Dict[str, Any]:
    trust = compute_desk_and_agent_trust(trades)
    proposal = dict(current_settings or {})
    quarantined_agents: List[str] = []
    notes: List[str] = []

    for ag in trust.get("agents", []):
        samples = int(ag.get("samples", 0) or 0)
        win_rate = float(ag.get("win_rate", 0.0) or 0.0)
        pnl = float(ag.get("realized_net_pnl", 0.0) or 0.0)
        if samples >= SHADOW_MIN_SAMPLES and win_rate < SHADOW_QUARANTINE_WIN_RATE and pnl < 0:
            quarantined_agents.append(ag["agent_id"])
            notes.append(f"Quarantine {ag['agent_id']} in shadow mode (win={win_rate}%, net=₹{pnl:,.2f}).")

    swing_cfg = dict(proposal.get("swing", {}))
    if trust.get("profit_factor", 0.0) < 1.0 and trust.get("v48_closed_count", 0) >= SHADOW_MIN_SAMPLES:
        swing_cfg["risk_per_trade_pct"] = max(0.5, round(float(swing_cfg.get("risk_per_trade_pct", 1.0)) * 0.75, 2))
        notes.append(f"Propose Swing risk_per_trade_pct -> {swing_cfg['risk_per_trade_pct']} until PF >= 1.5.")
    if swing_cfg:
        proposal["swing"] = swing_cfg

    return {
        "schema": "v4.9-shadow",
        "requires_manual_approval": True,
        "min_pf_improvement": SHADOW_MIN_PF_IMPROVEMENT,
        "current_profit_factor": trust.get("profit_factor", 0.0),
        "quarantined_agents": quarantined_agents,
        "proposed_desk_settings": proposal,
        "notes": notes,
    }

def save_shadow_proposal(payload: Dict[str, Any], path: Path = SHADOW_OUT_PATH) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return path
