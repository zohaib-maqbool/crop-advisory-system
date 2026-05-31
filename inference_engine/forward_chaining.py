"""
Forward Chaining Inference Engine
===================================
Implements the classic forward-chaining (data-driven) inference
algorithm for the expert system.

Algorithm:
  1. Initialise working memory (WM) from user-supplied facts.
  2. Load the knowledge base (all rules).
  3. Iterate through rules in priority order.
  4. For each rule, evaluate conditions against WM.
  5. If conditions are satisfied → fire the rule:
       a. Add conclusions to WM.
       b. Record rule as fired.
       c. Record explanation trace entry.
  6. Continue until no new rules fire (fixed-point / quiescence).
  7. Return fired rules + explanation trace.
"""

from knowledge_base import ALL_RULES
from fuzzy_logic.fuzzy_system import FuzzySystem


def run_forward_chaining(facts: dict) -> dict:
    """
    Main entry point for the inference engine.

    Parameters
    ----------
    facts : dict
        User-supplied environmental facts, e.g.:
          {
            "temperature": 36,
            "humidity": 28,
            "rainfall": 2,
            "wind_speed": 12,
            "soil_moisture": 18,
            "season": "Kharif",
            "soil_type": "Loamy",
            "forecast": "Sunny",
            "crop_type": "Wheat",
          }

    Returns
    -------
    dict with keys:
      - working_memory  : dict  (all derived facts)
      - fired_rules     : list  (each fired rule's data)
      - trace           : list  (step-by-step reasoning log)
      - fuzzy_data      : dict  (fuzzy memberships for each input)
    """

    # ── 1. Initialise working memory ─────────────────────────────────────
    working_memory = dict(facts)

    # ── 2. Fuzzify inputs ────────────────────────────────────────────────
    fuzzy = FuzzySystem(
        temperature   = facts.get("temperature", 25),
        humidity      = facts.get("humidity", 60),
        rainfall      = facts.get("rainfall", 10),
        soil_moisture = facts.get("soil_moisture", 40),
        wind_speed    = facts.get("wind_speed", 10),
    )
    fuzzy_data = fuzzy.fuzzify()
    dominant   = fuzzy.get_dominant_categories()

    # Inject fuzzy dominant categories into working memory
    for var, cat in dominant.items():
        working_memory[f"{var}_fuzzy"] = cat

    # ── 3. Prepare rule set sorted by priority ───────────────────────────
    sorted_rules = sorted(ALL_RULES, key=lambda r: r["priority"])

    fired_rules: list[dict] = []
    fired_ids:   set[str]   = set()
    trace:       list[dict] = []

    # ── 4–6. Forward chaining loop ───────────────────────────────────────
    changed = True
    iteration = 0

    while changed:
        changed = False
        iteration += 1
        trace.append({
            "iteration": iteration,
            "event": "cycle_start",
            "working_memory_snapshot": dict(working_memory),
        })

        for rule in sorted_rules:
            rid = rule["id"]
            if rid in fired_ids:
                continue  # Don't fire a rule twice

            # Evaluate condition
            try:
                condition_met = rule["conditions"](working_memory)
            except (KeyError, TypeError):
                condition_met = False

            if condition_met:
                # Count matched sub-conditions for specificity scoring
                matched = _count_matched_conditions(rule, working_memory)

                # Build fired-rule result record
                result = {
                    "id":                 rid,
                    "module":             rule["module"],
                    "priority":           rule["priority"],
                    "conclusion":         dict(rule["conclusion"]),
                    "certainty":          rule["certainty"],
                    "explanation":        rule["explanation"],
                    "matched_conditions": matched,
                }
                fired_rules.append(result)
                fired_ids.add(rid)
                changed = True   # at least one new rule fired → loop again

                # Merge conclusions into WM
                working_memory.update(rule["conclusion"])

                trace.append({
                    "iteration":   iteration,
                    "event":       "rule_fired",
                    "rule_id":     rid,
                    "module":      rule["module"],
                    "conclusion":  dict(rule["conclusion"]),
                    "certainty":   rule["certainty"],
                    "explanation": rule["explanation"],
                })

    trace.append({
        "iteration": iteration,
        "event":     "quiescence",
        "message":   "No new rules fired. Inference complete.",
    })

    return {
        "working_memory": working_memory,
        "fired_rules":    fired_rules,
        "trace":          trace,
        "fuzzy_data":     fuzzy_data,
    }


def _count_matched_conditions(rule: dict, facts: dict) -> int:
    """
    Heuristically count the number of fact-keys referenced by the rule's
    lambda that are present and non-None in the working memory.
    (Used for specificity in conflict resolution.)
    """
    import inspect
    try:
        src = inspect.getsource(rule["conditions"])
    except (OSError, TypeError):
        return 1

    relevant_keys = [
        "temperature", "humidity", "rainfall", "wind_speed",
        "soil_moisture", "season", "soil_type", "forecast", "crop_type",
    ]
    return sum(1 for k in relevant_keys if k in src and facts.get(k) is not None)
