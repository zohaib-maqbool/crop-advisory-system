"""
Conflict Resolution Module
===========================
When multiple rules fire for the same advisory module,
this module selects the most appropriate winner using
a layered strategy:

  1. Safety-critical override   – storm/rain overrides everything
  2. Priority ordering          – lower priority number wins
  3. Certainty score tiebreak   – higher certainty wins
  4. Specificity                – more conditions matched wins

The module also records WHY a conflict was resolved, which
feeds directly into the Explanation Engine.
"""

# Rules that ALWAYS override others in their module (safety-first)
SAFETY_OVERRIDE_CONCLUSIONS = {
    "irrigation": ["Not Required", "Delay – Rain Predicted"],
    "harvest":    ["Do NOT Harvest"],
    "fertilizer": ["Delay Application"],
}

# Modules where only ONE conclusion should survive
SINGLE_WINNER_MODULES = {
    "irrigation_advisory",
    "harvest_advisory",
    "fertilizer_advisory",
    "crop_recommendation",
}


def resolve_conflicts(fired_rules: list[dict]) -> tuple[list[dict], list[dict]]:
    """
    Accept a list of fired-rule result objects and return:
      - resolved_results : list of winning rules (one per module for single-winner)
      - conflict_log     : list of conflict/resolution records for explanation
    """
    if not fired_rules:
        return [], []

    # Group by module
    groups: dict[str, list[dict]] = {}
    for rule in fired_rules:
        mod = rule["module"]
        groups.setdefault(mod, []).append(rule)

    resolved_results = []
    conflict_log = []

    for module, rules in groups.items():
        if len(rules) == 1 or module not in SINGLE_WINNER_MODULES:
            # Multi-winner modules (pest_disease) – keep all
            resolved_results.extend(rules)
            continue

        # --- Multiple rules fired for a single-winner module ---
        winner, log_entry = _select_winner(module, rules)
        resolved_results.append(winner)
        conflict_log.append(log_entry)

    return resolved_results, conflict_log


def _select_winner(module: str, rules: list[dict]) -> tuple[dict, dict]:
    """Select one winner from competing rules; return (winner, log_entry)."""

    candidates = rules[:]
    strategy_used = "priority"

    # ── Step 1: Safety override ──────────────────────────────────────────
    safety_values = SAFETY_OVERRIDE_CONCLUSIONS.get(
        module.split("_")[0], []   # irrigation_advisory → irrigation
    )
    # Attempt key matching across common conclusion keys
    CONCLUSION_KEYS = ["irrigation", "harvest", "fertilizer"]

    safety_winners = []
    for r in candidates:
        for key in CONCLUSION_KEYS:
            val = r["conclusion"].get(key, "")
            for sv in safety_values:
                if sv.lower() in val.lower():
                    safety_winners.append(r)
                    break

    if safety_winners:
        candidates = safety_winners
        strategy_used = "safety_override"

    # ── Step 2: Priority ordering ────────────────────────────────────────
    best_priority = min(r["priority"] for r in candidates)
    priority_winners = [r for r in candidates if r["priority"] == best_priority]

    if len(priority_winners) < len(candidates):
        strategy_used = strategy_used if strategy_used == "safety_override" else "priority"

    candidates = priority_winners

    # ── Step 3: Certainty tiebreak ───────────────────────────────────────
    best_certainty = max(r["certainty"] for r in candidates)
    certainty_winners = [r for r in candidates if r["certainty"] == best_certainty]

    if len(certainty_winners) < len(candidates):
        strategy_used = strategy_used if strategy_used != "priority" else "certainty"

    candidates = certainty_winners

    # ── Step 4: Specificity (number of matched conditions) ───────────────
    best_matched = max(r.get("matched_conditions", 0) for r in candidates)
    final_winners = [r for r in candidates if r.get("matched_conditions", 0) == best_matched]

    winner = final_winners[0]  # deterministic first after all filters

    # Build conflict log entry
    losers = [r for r in rules if r["id"] != winner["id"]]
    log_entry = {
        "module": module,
        "competing_rules": [r["id"] for r in rules],
        "winner": winner["id"],
        "losers": [r["id"] for r in losers],
        "strategy": strategy_used,
        "explanation": _build_conflict_explanation(winner, losers, strategy_used),
    }

    return winner, log_entry


def _build_conflict_explanation(winner: dict, losers: list[dict], strategy: str) -> str:
    loser_ids = ", ".join(r["id"] for r in losers)
    strategy_labels = {
        "safety_override": (
            f"Rule {winner['id']} invokes a safety-critical conclusion "
            f"that overrides competing rules ({loser_ids}) regardless of priority."
        ),
        "priority": (
            f"Rule {winner['id']} (priority={winner['priority']}) has a higher priority "
            f"than competing rules ({loser_ids}); it therefore takes precedence."
        ),
        "certainty": (
            f"Rules {winner['id']} and competitors tied on priority; "
            f"rule {winner['id']} wins with higher certainty "
            f"({winner['certainty']}% vs lower scores)."
        ),
        "specificity": (
            f"After priority and certainty tie, rule {winner['id']} matched more "
            f"conditions than {loser_ids} and is therefore more specific."
        ),
    }
    return strategy_labels.get(strategy, f"Rule {winner['id']} selected by default ordering.")
