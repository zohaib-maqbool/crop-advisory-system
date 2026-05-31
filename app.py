"""
Weather-Based Crop Advisory Expert System
==========================================
Flask web application entry point.

Routes:
  /           → Home page
  /advisory   → Input form
  /results    → POST handler + results dashboard
  /knowledge  → Knowledge base browser
  /about      → AI concepts explanation
  /api/advise → JSON API endpoint
"""

import json
from flask import Flask, render_template, request, jsonify

from inference_engine.engine         import run_inference
from explanation.explanation_engine  import generate_explanation
from knowledge_base                  import (
    ALL_RULES, CROP_RULES, IRRIGATION_RULES,
    PEST_RULES, FERTILIZER_RULES, HARVEST_RULES
)

app = Flask(__name__)
app.secret_key = "wcaes-expert-system-2024"


# ── Helpers ───────────────────────────────────────────────────────────────

def _parse_form(form) -> dict:
    """Parse and type-cast form data to a facts dict."""
    def f(key, default=0.0):
        try:
            return float(form.get(key, default))
        except (ValueError, TypeError):
            return float(default)

    return {
        "temperature":   f("temperature", 28),
        "humidity":      f("humidity", 65),
        "rainfall":      f("rainfall", 10),
        "wind_speed":    f("wind_speed", 15),
        "soil_moisture": f("soil_moisture", 40),
        "season":        form.get("season", "Kharif"),
        "soil_type":     form.get("soil_type", "Loamy"),
        "forecast":      form.get("forecast", "Partly Cloudy"),
        "crop_type":     form.get("crop_type", "General"),
    }


def _rules_to_display(rules: list[dict]) -> list[dict]:
    """Prepare rules for display (strip lambda conditions)."""
    display = []
    for r in rules:
        row = {k: v for k, v in r.items() if k != "conditions"}
        row["conclusion_str"] = json.dumps(r["conclusion"], indent=0)
        display.append(row)
    return display


# ── Routes ────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    total_rules = len(ALL_RULES)
    stats = {
        "total_rules":   total_rules,
        "crop_rules":    len(CROP_RULES),
        "irr_rules":     len(IRRIGATION_RULES),
        "pest_rules":    len(PEST_RULES),
        "fert_rules":    len(FERTILIZER_RULES),
        "harvest_rules": len(HARVEST_RULES),
    }
    return render_template("index.html", stats=stats)


@app.route("/advisory")
def advisory():
    return render_template("advisory.html")


@app.route("/results", methods=["POST"])
def results():
    facts = _parse_form(request.form)

    # Run expert system
    inference_result = run_inference(facts)

    # Generate explanation
    explanation = generate_explanation(
        resolved_rules  = inference_result["resolved_rules"],
        conflict_log    = inference_result["conflict_log"],
        facts           = facts,
        fuzzy_data      = inference_result["fuzzy_data"],
    )

    # Prepare chart data
    chart_data = _build_chart_data(inference_result)

    return render_template(
        "result.html",
        facts            = facts,
        summaries        = inference_result["summaries"],
        risk_level       = inference_result["risk_level"],
        risk_score       = inference_result["risk_score"],
        avg_certainty    = inference_result["avg_certainty"],
        resolved_rules   = inference_result["resolved_rules"],
        conflict_log     = inference_result["conflict_log"],
        trace            = inference_result["trace"],
        fuzzy_data       = inference_result["fuzzy_data"],
        explanation      = explanation,
        chart_data       = json.dumps(chart_data),
        fired_count      = len(inference_result["fired_rules"]),
    )


@app.route("/knowledge")
def knowledge():
    rule_groups = {
        "Crop Recommendation":  _rules_to_display(CROP_RULES),
        "Irrigation Advisory":  _rules_to_display(IRRIGATION_RULES),
        "Pest & Disease":       _rules_to_display(PEST_RULES),
        "Fertilizer Advisory":  _rules_to_display(FERTILIZER_RULES),
        "Harvest Advisory":     _rules_to_display(HARVEST_RULES),
    }
    return render_template("rules.html", rule_groups=rule_groups,
                           total=len(ALL_RULES))


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/api/advise", methods=["POST"])
def api_advise():
    """JSON API endpoint for programmatic access."""
    data = request.get_json(force=True, silent=True) or {}
    facts = {
        "temperature":   float(data.get("temperature", 28)),
        "humidity":      float(data.get("humidity", 65)),
        "rainfall":      float(data.get("rainfall", 10)),
        "wind_speed":    float(data.get("wind_speed", 15)),
        "soil_moisture": float(data.get("soil_moisture", 40)),
        "season":        data.get("season", "Kharif"),
        "soil_type":     data.get("soil_type", "Loamy"),
        "forecast":      data.get("forecast", "Partly Cloudy"),
        "crop_type":     data.get("crop_type", "General"),
    }
    result = run_inference(facts)
    # Serialize summaries (remove non-serialisable all_results list)
    clean = {k: {sk: sv for sk, sv in v.items() if sk != "all_results"}
             for k, v in result["summaries"].items()}
    return jsonify({
        "summaries":    clean,
        "risk_level":   result["risk_level"],
        "risk_score":   result["risk_score"],
        "fired_rules":  len(result["fired_rules"]),
    })


# ── Chart helpers ─────────────────────────────────────────────────────────

def _build_chart_data(result: dict) -> dict:
    summaries = result["summaries"]
    labels, certainties = [], []
    for mod, data in summaries.items():
        labels.append(data["label"])
        certainties.append(data.get("certainty", 0))

    # Risk gauge
    risk_map = {"Low": 25, "Moderate": 60, "High": 90}
    risk_val = risk_map.get(result["risk_level"], 50)

    # Fuzzy radar data
    fuzzy = result.get("fuzzy_data", {})
    radar_labels, radar_values = [], []
    for var, fdata in fuzzy.items():
        dominant = fdata.get("dominant", "unknown")
        deg = fdata.get(dominant, 0.5)
        radar_labels.append(var.replace("_", " ").title())
        radar_values.append(round(deg * 100, 1))

    return {
        "certainty_labels":  labels,
        "certainty_values":  certainties,
        "risk_value":        risk_val,
        "radar_labels":      radar_labels,
        "radar_values":      radar_values,
    }


# ── Run ───────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host="0.0.0.0", port=port)