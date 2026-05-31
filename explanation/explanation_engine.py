"""
Explanation Engine
==================
Generates human-readable, structured explanations for every
recommendation produced by the inference engine.

For each module, it produces:
  - A reasoning chain (ordered rule firings)
  - The conditions that triggered each rule
  - Certainty scores and how they were derived
  - A plain-language summary suitable for a farmer

This is the heart of the XAI (Explainable AI) capability.
"""

from typing import Optional


# ── Condition templates ────────────────────────────────────────────────────
# Used to translate a fired rule back into plain English conditions
_CONDITION_TEMPLATES = {
    "temperature":    lambda v: f"Temperature is {v}°C",
    "humidity":       lambda v: f"Humidity is {v}%",
    "rainfall":       lambda v: f"Rainfall is {v} mm",
    "wind_speed":     lambda v: f"Wind speed is {v} km/h",
    "soil_moisture":  lambda v: f"Soil moisture is {v}%",
    "season":         lambda v: f"Season is {v}",
    "soil_type":      lambda v: f"Soil type is {v}",
    "forecast":       lambda v: f"Weather forecast is '{v}'",
    "crop_type":      lambda v: f"Selected crop is {v}",
}

_MODULE_SUMMARIES = {
    "crop_recommendation": "determines the most suitable crop",
    "irrigation_advisory": "decides irrigation urgency and amount",
    "pest_disease":        "assesses pest and disease risk",
    "fertilizer_advisory": "advises on fertilizer application",
    "harvest_advisory":    "evaluates harvesting conditions",
}


def generate_explanation(
    resolved_rules:  list[dict],
    conflict_log:    list[dict],
    facts:           dict,
    fuzzy_data:      Optional[dict] = None,
) -> dict:
    """
    Build a complete explanation object.

    Returns
    -------
    dict:
      - module_explanations : per-module reasoning chains
      - conflict_explanations : resolved conflicts
      - fuzzy_explanation : plain-English fuzzy memberships
      - overall_summary : one-paragraph human summary
    """

    module_explanations = _build_module_explanations(resolved_rules, facts)
    conflict_explanations = _build_conflict_explanations(conflict_log)
    fuzzy_explanation = _build_fuzzy_explanation(fuzzy_data or {})
    overall_summary = _build_overall_summary(resolved_rules, facts)

    return {
        "module_explanations":   module_explanations,
        "conflict_explanations": conflict_explanations,
        "fuzzy_explanation":     fuzzy_explanation,
        "overall_summary":       overall_summary,
    }


def _build_module_explanations(rules: list[dict], facts: dict) -> dict:
    """Group rules by module and create reasoning-chain entries."""
    modules: dict[str, list] = {}
    for rule in rules:
        modules.setdefault(rule["module"], []).append(rule)

    explanations = {}
    for mod, mod_rules in modules.items():
        chain = []
        for rule in sorted(mod_rules, key=lambda r: r["priority"]):
            conditions_fired = _describe_conditions(rule, facts)
            chain.append({
                "rule_id":           rule["id"],
                "priority":          rule["priority"],
                "conditions_fired":  conditions_fired,
                "conclusion":        rule["conclusion"],
                "certainty":         rule["certainty"],
                "reasoning":         rule["explanation"],
                "certainty_basis":   _certainty_basis(rule),
            })
        explanations[mod] = {
            "module_label": _MODULE_SUMMARIES.get(mod, mod),
            "chain":        chain,
        }
    return explanations


def _describe_conditions(rule: dict, facts: dict) -> list[str]:
    """Return a list of matched condition strings for a rule."""
    descriptions = []
    for key, template in _CONDITION_TEMPLATES.items():
        val = facts.get(key)
        if val is not None:
            descriptions.append(template(val))
    return descriptions


def _certainty_basis(rule: dict) -> str:
    """Explain how certainty was determined."""
    c = rule["certainty"]
    p = rule["priority"]
    m = rule.get("matched_conditions", 1)

    if c >= 90:
        return (
            f"Very high certainty ({c}%) because {m} critical conditions "
            f"all matched with priority level {p}."
        )
    elif c >= 80:
        return (
            f"High certainty ({c}%) because multiple relevant conditions "
            f"matched at priority {p}."
        )
    elif c >= 70:
        return (
            f"Moderate certainty ({c}%) — some conditions matched but "
            f"the scenario has less specificity (priority {p})."
        )
    else:
        return (
            f"Lower certainty ({c}%) because the matched conditions are "
            f"partial or the rule is a broader fallback (priority {p})."
        )


def _build_conflict_explanations(conflict_log: list[dict]) -> list[dict]:
    """Convert the conflict-resolution log into readable entries."""
    entries = []
    for entry in conflict_log:
        entries.append({
            "module":     entry["module"],
            "winner":     entry["winner"],
            "losers":     entry["losers"],
            "strategy":   entry["strategy"].replace("_", " ").title(),
            "explanation": entry["explanation"],
        })
    return entries


def _build_fuzzy_explanation(fuzzy_data: dict) -> list[dict]:
    """Describe fuzzy memberships in plain English."""
    entries = []
    for var, data in fuzzy_data.items():
        dominant = data.get("dominant", "unknown")
        value    = data.get("value", "N/A")
        label    = var.replace("_", " ").title()

        memberships = {
            k: v for k, v in data.items()
            if k not in ("value", "dominant") and v > 0
        }
        top_three = sorted(memberships.items(), key=lambda x: -x[1])[:3]
        mem_str = "; ".join(
            f"{cat.replace('_', ' ')} ({round(deg*100)}%)"
            for cat, deg in top_three
        )

        entries.append({
            "variable":    label,
            "value":       value,
            "dominant":    dominant.replace("_", " ").title(),
            "memberships": mem_str or "—",
            "description": (
                f"{label} = {value} is classified as '{dominant.replace('_',' ')}' "
                f"with partial memberships in: {mem_str}."
            )
        })
    return entries


def _build_overall_summary(rules: list[dict], facts: dict) -> str:
    """Compose a one-paragraph plain-English farm advisory summary."""
    if not rules:
        return (
            "Insufficient data was provided to generate recommendations. "
            "Please enter all environmental parameters."
        )

    modules_covered = {r["module"] for r in rules}
    temp  = facts.get("temperature", "N/A")
    hum   = facts.get("humidity", "N/A")
    rain  = facts.get("rainfall", "N/A")
    season = facts.get("season", "the current")

    lines = [
        f"Based on the provided conditions — {temp}°C temperature, "
        f"{hum}% humidity, {rain} mm rainfall — the system activated "
        f"{len(rules)} rule(s) covering {len(modules_covered)} advisory module(s) "
        f"for the {season} season."
    ]

    for rule in rules:
        top_key = next(iter(rule["conclusion"]))
        top_val = rule["conclusion"][top_key]
        lines.append(
            f"Rule {rule['id']} ({rule['module'].replace('_',' ')}) concluded: "
            f"{top_key} = {top_val} with {rule['certainty']}% certainty."
        )

    return " ".join(lines)
