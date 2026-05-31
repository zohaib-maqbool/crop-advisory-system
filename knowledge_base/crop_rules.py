"""
Crop Recommendation Rules  — FIXED thresholds + fallback rules
"""

CROP_RULES = [

    # ── RICE ─────────────────────────────────────────────────────────────
    {
        "id": "CR-01", "module": "crop_recommendation", "priority": 1,
        "conditions": lambda f: (
            f["temperature"] >= 22 and f["temperature"] <= 38 and
            f["humidity"] >= 60 and f["rainfall"] >= 40 and
            f["season"] in ["Kharif", "Summer"]
        ),
        "conclusion": {"recommended_crop": "Rice", "suitability": "High"},
        "certainty": 91,
        "explanation": "Rice thrives in warm humid Kharif/Summer with temp 22–38°C, humidity ≥60%, rainfall ≥40 mm."
    },
    {
        "id": "CR-02", "module": "crop_recommendation", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 20 and f["temperature"] <= 40 and
            f["humidity"] >= 55 and f["season"] in ["Kharif", "Summer"]
        ),
        "conclusion": {"recommended_crop": "Rice", "suitability": "Moderate"},
        "certainty": 74,
        "explanation": "Rice is viable in warm humid Kharif/Summer conditions even with moderate rainfall."
    },

    # ── WHEAT ────────────────────────────────────────────────────────────
    {
        "id": "CR-03", "module": "crop_recommendation", "priority": 1,
        "conditions": lambda f: (
            f["temperature"] >= 8 and f["temperature"] <= 28 and
            f["season"] == "Rabi"
        ),
        "conclusion": {"recommended_crop": "Wheat", "suitability": "High"},
        "certainty": 90,
        "explanation": "Wheat is the primary Rabi crop in cool temperatures (8–28°C)."
    },
    {
        "id": "CR-04", "module": "crop_recommendation", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 6 and f["temperature"] <= 30 and
            f["humidity"] >= 30 and f["humidity"] <= 75 and
            f["season"] == "Rabi"
        ),
        "conclusion": {"recommended_crop": "Wheat", "suitability": "Moderate"},
        "certainty": 70,
        "explanation": "Wheat can grow across a broader Rabi temperature/humidity range."
    },

    # ── COTTON ───────────────────────────────────────────────────────────
    {
        "id": "CR-05", "module": "crop_recommendation", "priority": 1,
        "conditions": lambda f: (
            f["temperature"] >= 24 and f["temperature"] <= 42 and
            f["season"] == "Kharif" and
            f["soil_type"] in ["Black Cotton", "Loamy", "Sandy Loam"]
        ),
        "conclusion": {"recommended_crop": "Cotton", "suitability": "High"},
        "certainty": 88,
        "explanation": "Cotton thrives in warm (24–42°C) Kharif on black cotton or loamy soils."
    },

    # ── SUGARCANE ────────────────────────────────────────────────────────
    {
        "id": "CR-06", "module": "crop_recommendation", "priority": 1,
        "conditions": lambda f: (
            f["temperature"] >= 25 and f["temperature"] <= 40 and
            f["humidity"] >= 55 and
            f["season"] in ["Kharif", "Summer"]
        ),
        "conclusion": {"recommended_crop": "Sugarcane", "suitability": "High"},
        "certainty": 87,
        "explanation": "Sugarcane needs warm (25–40°C), humid (≥55%) Kharif/Summer conditions."
    },

    # ── MAIZE ────────────────────────────────────────────────────────────
    {
        "id": "CR-07", "module": "crop_recommendation", "priority": 1,
        "conditions": lambda f: (
            f["temperature"] >= 16 and f["temperature"] <= 35 and
            f["humidity"] >= 40 and
            f["season"] in ["Kharif", "Rabi", "Summer"]
        ),
        "conclusion": {"recommended_crop": "Maize", "suitability": "High"},
        "certainty": 86,
        "explanation": "Maize grows in a wide temp range (16–35°C) with moderate humidity across seasons."
    },

    # ── MUSTARD ──────────────────────────────────────────────────────────
    {
        "id": "CR-08", "module": "crop_recommendation", "priority": 1,
        "conditions": lambda f: (
            f["temperature"] >= 7 and f["temperature"] <= 27 and
            f["season"] == "Rabi"
        ),
        "conclusion": {"recommended_crop": "Mustard", "suitability": "High"},
        "certainty": 84,
        "explanation": "Mustard thrives in cool Rabi conditions (7–27°C)."
    },

    # ── GROUNDNUT ────────────────────────────────────────────────────────
    {
        "id": "CR-09", "module": "crop_recommendation", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 22 and f["temperature"] <= 38 and
            f["soil_type"] in ["Sandy", "Sandy Loam", "Loamy"]
        ),
        "conclusion": {"recommended_crop": "Groundnut", "suitability": "High"},
        "certainty": 83,
        "explanation": "Groundnut grows in warm (22–38°C) well-drained sandy or loamy soils."
    },

    # ── SOYBEAN ──────────────────────────────────────────────────────────
    {
        "id": "CR-10", "module": "crop_recommendation", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 18 and f["temperature"] <= 32 and
            f["humidity"] >= 50 and f["season"] == "Kharif"
        ),
        "conclusion": {"recommended_crop": "Soybean", "suitability": "High"},
        "certainty": 82,
        "explanation": "Soybean needs warm-humid Kharif conditions (18–32°C, humidity ≥50%)."
    },

    # ── SUNFLOWER ────────────────────────────────────────────────────────
    {
        "id": "CR-11", "module": "crop_recommendation", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 15 and f["temperature"] <= 37 and
            f["season"] in ["Rabi", "Summer", "Kharif"]
        ),
        "conclusion": {"recommended_crop": "Sunflower", "suitability": "High"},
        "certainty": 79,
        "explanation": "Sunflower is adaptable across seasons at 15–37°C."
    },

    # ── BARLEY ───────────────────────────────────────────────────────────
    {
        "id": "CR-12", "module": "crop_recommendation", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 5 and f["temperature"] <= 25 and
            f["season"] == "Rabi" and f["humidity"] <= 70
        ),
        "conclusion": {"recommended_crop": "Barley", "suitability": "High"},
        "certainty": 81,
        "explanation": "Barley is drought-tolerant; thrives in cool (5–25°C) dry Rabi conditions."
    },

    # ── CHICKPEA ─────────────────────────────────────────────────────────
    {
        "id": "CR-13", "module": "crop_recommendation", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 12 and f["temperature"] <= 30 and
            f["season"] == "Rabi" and f["humidity"] <= 65
        ),
        "conclusion": {"recommended_crop": "Chickpea", "suitability": "High"},
        "certainty": 80,
        "explanation": "Chickpea suits cool dry Rabi (12–30°C, humidity ≤65%)."
    },

    # ── SORGHUM – drought resistant ───────────────────────────────────────
    {
        "id": "CR-14", "module": "crop_recommendation", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 28 and f["humidity"] <= 45 and
            f["season"] in ["Kharif", "Summer"]
        ),
        "conclusion": {"recommended_crop": "Sorghum (Jowar)", "suitability": "High"},
        "certainty": 85,
        "explanation": "Sorghum is highly drought-tolerant for hot (≥28°C) dry Kharif/Summer."
    },

    # ── DEEP WATER RICE ───────────────────────────────────────────────────
    {
        "id": "CR-15", "module": "crop_recommendation", "priority": 1,
        "conditions": lambda f: (
            f["rainfall"] >= 150 and f["soil_moisture"] >= 75 and
            f["season"] == "Kharif"
        ),
        "conclusion": {"recommended_crop": "Deep-Water Rice", "suitability": "High"},
        "certainty": 87,
        "explanation": "Extremely wet Kharif (rain ≥150 mm, soil ≥75%) suits flood-tolerant rice."
    },

    # ── GENERAL FALLBACK ──────────────────────────────────────────────────
    {
        "id": "CR-16", "module": "crop_recommendation", "priority": 5,
        "conditions": lambda f: True,   # always fires as fallback
        "conclusion": {"recommended_crop": "Consult Local Agronomist", "suitability": "Variable"},
        "certainty": 50,
        "explanation": "Conditions do not strongly match any specific crop; consult a local expert."
    },
]
