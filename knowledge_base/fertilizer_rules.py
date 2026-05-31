"""
Fertilizer & Harvest Advisory Rules — FIXED with relaxed thresholds + fallbacks
"""

FERTILIZER_RULES = [

    # ── DELAY ────────────────────────────────────────────────────────────
    {
        "id": "FR-01", "module": "fertilizer_advisory", "priority": 1,
        "conditions": lambda f: f["rainfall"] > 50,
        "conclusion": {"fertilizer": "Delay Application", "fertilizer_type": "—",
                       "reason": "Heavy rain will wash fertilizer away"},
        "certainty": 93,
        "explanation": "Heavy rainfall (>50 mm) causes fertilizer leaching; delay until soil drains."
    },
    {
        "id": "FR-02", "module": "fertilizer_advisory", "priority": 1,
        "conditions": lambda f: f["forecast"] in ["Rain", "Heavy Rain", "Thunderstorm", "Storm"],
        "conclusion": {"fertilizer": "Delay Application", "fertilizer_type": "—",
                       "reason": "Imminent rain will wash fertilizer away"},
        "certainty": 88,
        "explanation": "Rain is forecast; applying fertilizer now risks total nutrient loss."
    },
    {
        "id": "FR-03", "module": "fertilizer_advisory", "priority": 2,
        "conditions": lambda f: f["soil_moisture"] >= 70,
        "conclusion": {"fertilizer": "Delay Application", "fertilizer_type": "—",
                       "reason": "Waterlogged soil blocks nutrient uptake"},
        "certainty": 84,
        "explanation": "Waterlogged soil (≥70%) causes anaerobic conditions that prevent fertilizer uptake."
    },
    {
        "id": "FR-04", "module": "fertilizer_advisory", "priority": 2,
        "conditions": lambda f: f["temperature"] < 12,
        "conclusion": {"fertilizer": "Delay Application", "fertilizer_type": "—",
                       "reason": "Cold soil slows nutrient release"},
        "certainty": 81,
        "explanation": "Below 12°C, soil microbial activity slows; fertilizer is locked and unavailable."
    },

    # ── REDUCE ───────────────────────────────────────────────────────────
    {
        "id": "FR-05", "module": "fertilizer_advisory", "priority": 3,
        "conditions": lambda f: (
            f["rainfall"] >= 30 and f["soil_moisture"] >= 55
        ),
        "conclusion": {"fertilizer": "Reduce Dosage (50%)", "fertilizer_type": "Slow-release",
                       "reason": "Wet conditions reduce fertilizer efficiency"},
        "certainty": 75,
        "explanation": "Moderate rainfall and wet soil reduce fertilizer efficiency; use slow-release at half rate."
    },

    # ── APPLY ────────────────────────────────────────────────────────────
    {
        "id": "FR-06", "module": "fertilizer_advisory", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 14 and f["temperature"] <= 32 and
            f["soil_moisture"] >= 25 and f["soil_moisture"] <= 65 and
            f["forecast"] not in ["Rain", "Heavy Rain", "Thunderstorm", "Storm"]
        ),
        "conclusion": {"fertilizer": "Apply Now", "fertilizer_type": "Nitrogenous (Urea/DAP)",
                       "reason": "Optimal conditions for nitrogen uptake"},
        "certainty": 83,
        "explanation": "Good temperature (14–32°C) and adequate moisture (25–65%) with no rain forecast — ideal for nitrogen application."
    },
    {
        "id": "FR-07", "module": "fertilizer_advisory", "priority": 3,
        "conditions": lambda f: (
            f["temperature"] >= 18 and f["soil_moisture"] >= 25 and
            f["soil_type"] in ["Sandy", "Sandy Loam"] and
            f["forecast"] not in ["Rain", "Heavy Rain", "Thunderstorm"]
        ),
        "conclusion": {"fertilizer": "Apply Now", "fertilizer_type": "Potash (MOP/SOP)",
                       "reason": "Sandy soils deplete potassium quickly"},
        "certainty": 77,
        "explanation": "Sandy soils lose potassium quickly; apply potash when warm and moist."
    },
    {
        "id": "FR-08", "module": "fertilizer_advisory", "priority": 3,
        "conditions": lambda f: (
            f["soil_moisture"] >= 20 and f["temperature"] >= 16 and
            f["forecast"] not in ["Rain", "Heavy Rain", "Thunderstorm", "Storm"]
        ),
        "conclusion": {"fertilizer": "Apply Now", "fertilizer_type": "Phosphatic (SSP/TSP)",
                       "reason": "Good conditions for phosphorus uptake"},
        "certainty": 74,
        "explanation": "Adequate moisture (≥20%) and temperature (≥16°C) with no rain forecast suits phosphorus application."
    },
    {
        "id": "FR-09", "module": "fertilizer_advisory", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] > 33 and f["soil_moisture"] < 25
        ),
        "conclusion": {"fertilizer": "Use Foliar Spray", "fertilizer_type": "Liquid micronutrients",
                       "reason": "Dry soil reduces basal fertilizer uptake"},
        "certainty": 79,
        "explanation": "Hot, dry conditions prevent root uptake; foliar spray of micronutrients is more effective."
    },

    # ── FALLBACK ─────────────────────────────────────────────────────────
    {
        "id": "FR-10", "module": "fertilizer_advisory", "priority": 5,
        "conditions": lambda f: True,
        "conclusion": {"fertilizer": "Consult Soil Test Report", "fertilizer_type": "As per test",
                       "reason": "No strong signal; base on soil test"},
        "certainty": 52,
        "explanation": "Conditions are mixed; conduct a soil test for precise fertilizer recommendations."
    },
]


HARVEST_RULES = [

    # ── DO NOT HARVEST ────────────────────────────────────────────────────
    {
        "id": "HA-01", "module": "harvest_advisory", "priority": 1,
        "conditions": lambda f: (
            f["forecast"] in ["Heavy Rain", "Thunderstorm", "Storm"] or f["rainfall"] > 40
        ),
        "conclusion": {"harvest": "Do NOT Harvest", "harvest_reason": "Rain/storm will damage harvested crop"},
        "certainty": 96,
        "explanation": "Heavy rain or storm will damage cut crops, cause grain sprouting and mould."
    },
    {
        "id": "HA-02", "module": "harvest_advisory", "priority": 1,
        "conditions": lambda f: f["wind_speed"] > 50,
        "conclusion": {"harvest": "Do NOT Harvest", "harvest_reason": "Storm-force winds unsafe"},
        "certainty": 97,
        "explanation": "Storm-force winds (>50 km/h) make harvesting unsafe for workers and machinery."
    },
    {
        "id": "HA-03", "module": "harvest_advisory", "priority": 1,
        "conditions": lambda f: (
            f["humidity"] > 85 and f["soil_moisture"] >= 65
        ),
        "conclusion": {"harvest": "Do NOT Harvest", "harvest_reason": "Excessive moisture causes post-harvest losses"},
        "certainty": 90,
        "explanation": "Very high humidity (>85%) and waterlogged soil cause grain mould and quality loss."
    },

    # ── DELAY ─────────────────────────────────────────────────────────────
    {
        "id": "HA-04", "module": "harvest_advisory", "priority": 2,
        "conditions": lambda f: (
            f["forecast"] in ["Rain", "Partly Cloudy"] and f["humidity"] > 65
        ),
        "conclusion": {"harvest": "Delay 24–48 hours", "harvest_reason": "Rain forecast and high humidity risk moisture damage"},
        "certainty": 82,
        "explanation": "Rain forecast combined with high humidity (>65%) risks wetting harvested grain."
    },
    {
        "id": "HA-05", "module": "harvest_advisory", "priority": 2,
        "conditions": lambda f: f["wind_speed"] >= 30 and f["wind_speed"] <= 50,
        "conclusion": {"harvest": "Delay – High Winds", "harvest_reason": "Strong winds risk crop losses"},
        "certainty": 80,
        "explanation": "Strong winds (30–50 km/h) can scatter grain and create machinery hazards."
    },
    {
        "id": "HA-06", "module": "harvest_advisory", "priority": 3,
        "conditions": lambda f: f["humidity"] >= 70 and f["rainfall"] >= 15,
        "conclusion": {"harvest": "Delay 12–24 hours", "harvest_reason": "Recent rain; allow field to dry"},
        "certainty": 75,
        "explanation": "Recent rainfall (≥15 mm) and high humidity (≥70%) have left the crop wet."
    },

    # ── PROCEED WITH CAUTION ─────────────────────────────────────────────
    {
        "id": "HA-07", "module": "harvest_advisory", "priority": 3,
        "conditions": lambda f: (
            f["humidity"] >= 55 and f["humidity"] < 70 and f["wind_speed"] >= 18
        ),
        "conclusion": {"harvest": "Proceed with Caution", "harvest_reason": "Moderate wind/humidity; watch for changes"},
        "certainty": 69,
        "explanation": "Moderate humidity and wind allow harvesting but conditions could deteriorate."
    },

    # ── GOOD TO HARVEST ───────────────────────────────────────────────────
    {
        "id": "HA-08", "module": "harvest_advisory", "priority": 4,
        "conditions": lambda f: (
            f["humidity"] < 60 and f["wind_speed"] < 20 and f["rainfall"] < 10 and
            f["forecast"] in ["Sunny", "Clear", "Partly Cloudy", "Hot"]
        ),
        "conclusion": {"harvest": "Good to Harvest", "harvest_reason": "Dry, calm conditions are ideal"},
        "certainty": 92,
        "explanation": "Low humidity, calm winds, minimal rain and dry forecast — optimal harvest conditions."
    },
    {
        "id": "HA-09", "module": "harvest_advisory", "priority": 4,
        "conditions": lambda f: (
            f["humidity"] < 70 and f["wind_speed"] < 28 and f["rainfall"] < 15
        ),
        "conclusion": {"harvest": "Good to Harvest", "harvest_reason": "Acceptable conditions for harvesting"},
        "certainty": 84,
        "explanation": "Reasonable humidity, light wind and minimal rain allow safe harvesting."
    },

    # ── FALLBACK ──────────────────────────────────────────────────────────
    {
        "id": "HA-10", "module": "harvest_advisory", "priority": 5,
        "conditions": lambda f: True,
        "conclusion": {"harvest": "Check Conditions Before Harvesting", "harvest_reason": "Mixed signals; manual assessment needed"},
        "certainty": 50,
        "explanation": "Conditions are borderline; physically inspect crop moisture before harvesting."
    },
]
