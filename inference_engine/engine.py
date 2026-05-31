"""
Inference Engine Orchestrator
==============================
Ties together forward chaining, conflict resolution, and
risk assessment into a single public API used by app.py.
"""

from inference_engine.forward_chaining   import run_forward_chaining
from inference_engine.conflict_resolution import resolve_conflicts


# ── Risk-level scoring weights ────────────────────────────────────────────
_RISK_WEIGHTS = {
    # Pest / disease risk contributions
    "High":          3,
    "Moderate-High": 2,
    "Moderate":      1,
    "Low":           0,
    # Irrigation urgency contributions
    "Urgent":        2,
    # Harvest danger
    "Do NOT Harvest": 3,
    "Delay":          1,
    # Fertilizer issue
    "Delay Application": 1,
}


def run_inference(facts: dict) -> dict:
    """
    Full pipeline:
      1. Forward chaining  → raw fired rules
      2. Conflict resolution → resolved rules + conflict log
      3. Risk assessment   → overall risk level
      4. Module summaries  → per-module top recommendation

    Returns a comprehensive results dict consumed by the Flask app.
    """

    # ── Forward chaining ─────────────────────────────────────────────────
    fc_result = run_forward_chaining(facts)
    fired_rules = fc_result["fired_rules"]

    # ── Conflict resolution ───────────────────────────────────────────────
    resolved, conflict_log = resolve_conflicts(fired_rules)

    # ── Build module summaries ────────────────────────────────────────────
    summaries = _build_summaries(resolved)

    # ── Risk assessment ────────────────────────────────────────────────────
    risk_level, risk_score = _compute_risk(resolved, facts)

    # ── Certainty aggregation ─────────────────────────────────────────────
    avg_certainty = (
        round(sum(r["certainty"] for r in resolved) / len(resolved), 1)
        if resolved else 0
    )

    return {
        # Core advisory
        "summaries":      summaries,
        "risk_level":     risk_level,
        "risk_score":     risk_score,
        "avg_certainty":  avg_certainty,

        # Detail
        "resolved_rules": resolved,
        "conflict_log":   conflict_log,
        "trace":          fc_result["trace"],
        "fuzzy_data":     fc_result["fuzzy_data"],
        "working_memory": fc_result["working_memory"],

        # Raw fired (for knowledge-base view)
        "fired_rules":    fired_rules,
    }


def _build_summaries(resolved: list[dict]) -> dict:
    """Extract top recommendation for each advisory module."""
    modules = {
        "crop_recommendation": {
            "label": "Crop Recommendation",
            "icon": "seedling",
            "color": "success",
        },
        "irrigation_advisory": {
            "label": "Irrigation Advisory",
            "icon": "tint",
            "color": "primary",
        },
        "pest_disease": {
            "label": "Pest & Disease Risk",
            "icon": "bug",
            "color": "warning",
        },
        "fertilizer_advisory": {
            "label": "Fertilizer Advisory",
            "icon": "flask",
            "color": "info",
        },
        "harvest_advisory": {
            "label": "Harvest Advisory",
            "icon": "tractor",
            "color": "secondary",
        },
    }

    summaries = {}
    for mod, meta in modules.items():
        mod_rules = [r for r in resolved if r["module"] == mod]
        if not mod_rules:
            summaries[mod] = {**meta, "result": "Insufficient data", "certainty": 0, "rules": []}
            continue

        # Best rule = highest certainty
        best = max(mod_rules, key=lambda r: r["certainty"])
        summaries[mod] = {
            **meta,
            "result":    _format_conclusion(best["conclusion"]),
            "certainty": best["certainty"],
            "explanation": best["explanation"],
            "rules":     [r["id"] for r in mod_rules],
            "all_results": mod_rules,
        }

    return summaries


def _format_conclusion(conclusion: dict) -> str:
    """Convert a conclusion dict to a human-readable string."""
    PRIORITY_KEYS = [
        "recommended_crop", "irrigation", "risk", "fertilizer", "harvest"
    ]
    for key in PRIORITY_KEYS:
        if key in conclusion:
            val = conclusion[key]
            # Append secondary info if available
            if key == "recommended_crop" and "suitability" in conclusion:
                return f"{val} (Suitability: {conclusion['suitability']})"
            if key == "irrigation" and "irrigation_amount" in conclusion:
                return f"{val} — {conclusion['irrigation_amount']}"
            if key == "risk" and "level" in conclusion:
                return f"{conclusion['level']} {val} Risk"
            if key == "fertilizer" and "fertilizer_type" in conclusion:
                ftype = conclusion.get("fertilizer_type", "")
                return f"{val}" + (f" ({ftype})" if ftype and ftype != "—" else "")
            if key == "harvest" and "harvest_reason" in conclusion:
                return val
            return val
    return str(conclusion)


def _compute_risk(resolved: list[dict], facts: dict) -> tuple[str, int]:
    """
    Aggregate an overall farm risk score from resolved rules
    plus raw weather severity checks.
    """
    score = 0

    for rule in resolved:
        conc = rule["conclusion"]
        for val in conc.values():
            score += _RISK_WEIGHTS.get(str(val), 0)

    # Raw weather severity bonus
    temp  = facts.get("temperature", 25)
    hum   = facts.get("humidity", 60)
    rain  = facts.get("rainfall", 10)
    wind  = facts.get("wind_speed", 10)
    fc    = facts.get("forecast", "")

    if temp > 40:            score += 2
    if temp < 5:             score += 2
    if rain > 100:           score += 3
    if wind > 60:            score += 3
    if hum > 90:             score += 1
    if fc in ["Storm", "Thunderstorm", "Heavy Rain"]: score += 3

    # Map score to label
    if score >= 8:
        return "High", min(score, 15)
    elif score >= 4:
        return "Moderate", score
    else:
        return "Low", score
