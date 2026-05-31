"""
Irrigation Advisory Rules — FIXED with relaxed thresholds + fallbacks
"""

IRRIGATION_RULES = [

    # ── NOT REQUIRED / DELAY ─────────────────────────────────────────────
    {
        "id": "IR-01", "module": "irrigation_advisory", "priority": 1,
        "conditions": lambda f: f["soil_moisture"] >= 65,
        "conclusion": {"irrigation": "Not Required", "irrigation_amount": "None"},
        "certainty": 93,
        "explanation": "Soil is already very wet (≥65%); additional irrigation risks waterlogging."
    },
    {
        "id": "IR-02", "module": "irrigation_advisory", "priority": 1,
        "conditions": lambda f: f["rainfall"] >= 40,
        "conclusion": {"irrigation": "Not Required", "irrigation_amount": "None"},
        "certainty": 91,
        "explanation": "Heavy recent rainfall (≥40 mm) has adequately wetted the soil."
    },
    {
        "id": "IR-03", "module": "irrigation_advisory", "priority": 2,
        "conditions": lambda f: f["forecast"] in ["Rain", "Heavy Rain", "Thunderstorm", "Storm"],
        "conclusion": {"irrigation": "Delay – Rain Predicted", "irrigation_amount": "None"},
        "certainty": 88,
        "explanation": "Rain is forecast; delay irrigation to avoid waste and waterlogging."
    },
    {
        "id": "IR-04", "module": "irrigation_advisory", "priority": 2,
        "conditions": lambda f: (
            f["soil_moisture"] >= 50 and f["humidity"] >= 70
        ),
        "conclusion": {"irrigation": "Not Required", "irrigation_amount": "None"},
        "certainty": 82,
        "explanation": "Adequate soil moisture (≥50%) with high ambient humidity means no irrigation needed."
    },

    # ── URGENT IRRIGATION ────────────────────────────────────────────────
    {
        "id": "IR-05", "module": "irrigation_advisory", "priority": 1,
        "conditions": lambda f: (
            f["soil_moisture"] < 20 and f["temperature"] > 28
        ),
        "conclusion": {"irrigation": "Urgent", "irrigation_amount": "Heavy"},
        "certainty": 95,
        "explanation": "Critically dry soil (<20%) combined with high temperature (>28°C) demands urgent irrigation."
    },
    {
        "id": "IR-06", "module": "irrigation_advisory", "priority": 1,
        "conditions": lambda f: (
            f["temperature"] > 35 and f["humidity"] < 35 and f["rainfall"] < 10
        ),
        "conclusion": {"irrigation": "Urgent", "irrigation_amount": "Heavy"},
        "certainty": 93,
        "explanation": "Extreme heat (>35°C), very low humidity (<35%), and minimal rain demand urgent irrigation."
    },
    {
        "id": "IR-07", "module": "irrigation_advisory", "priority": 2,
        "conditions": lambda f: (
            f["soil_moisture"] < 30 and f["temperature"] > 25 and
            f["forecast"] in ["Sunny", "Hot", "Clear"]
        ),
        "conclusion": {"irrigation": "Urgent", "irrigation_amount": "Moderate-Heavy"},
        "certainty": 88,
        "explanation": "Low soil moisture (<30%) with hot forecast will rapidly dry the field."
    },

    # ── MODERATE IRRIGATION ──────────────────────────────────────────────
    {
        "id": "IR-08", "module": "irrigation_advisory", "priority": 3,
        "conditions": lambda f: (
            f["soil_moisture"] >= 20 and f["soil_moisture"] < 40 and
            f["rainfall"] < 25
        ),
        "conclusion": {"irrigation": "Moderate", "irrigation_amount": "Moderate"},
        "certainty": 80,
        "explanation": "Soil moisture is moderate-low (20–40%) with little recent rainfall; irrigate soon."
    },
    {
        "id": "IR-09", "module": "irrigation_advisory", "priority": 3,
        "conditions": lambda f: (
            f["temperature"] > 28 and f["soil_moisture"] < 45 and
            f["humidity"] < 55
        ),
        "conclusion": {"irrigation": "Moderate", "irrigation_amount": "Moderate"},
        "certainty": 77,
        "explanation": "Warm temperature (>28°C) with moderate-low soil moisture and low humidity warrants irrigation."
    },

    # ── LIGHT IRRIGATION ─────────────────────────────────────────────────
    {
        "id": "IR-10", "module": "irrigation_advisory", "priority": 4,
        "conditions": lambda f: (
            f["soil_moisture"] >= 40 and f["soil_moisture"] < 55 and
            f["rainfall"] < 15 and f["temperature"] >= 20
        ),
        "conclusion": {"irrigation": "Light", "irrigation_amount": "Light"},
        "certainty": 67,
        "explanation": "Soil is adequately moist (40–55%) but some supplemental irrigation helps in warm weather."
    },

    # ── FALLBACK ──────────────────────────────────────────────────────────
    {
        "id": "IR-11", "module": "irrigation_advisory", "priority": 5,
        "conditions": lambda f: True,
        "conclusion": {"irrigation": "Monitor Soil Moisture", "irrigation_amount": "As Needed"},
        "certainty": 55,
        "explanation": "No strong irrigation signal detected; monitor soil moisture regularly."
    },
]
