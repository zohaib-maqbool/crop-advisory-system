"""
Pest & Disease Risk Rules — FIXED with relaxed thresholds + fallbacks
"""

PEST_RULES = [

    # ── FUNGAL DISEASE ───────────────────────────────────────────────────
    {
        "id": "PD-01", "module": "pest_disease", "priority": 1,
        "conditions": lambda f: (
            f["humidity"] > 75 and f["temperature"] >= 18 and f["temperature"] <= 32
        ),
        "conclusion": {"risk": "Fungal Disease", "level": "High", "action": "Apply fungicide immediately"},
        "certainty": 89,
        "explanation": "High humidity (>75%) with warm temperature (18–32°C) creates ideal fungal disease conditions."
    },
    {
        "id": "PD-02", "module": "pest_disease", "priority": 2,
        "conditions": lambda f: (
            f["humidity"] > 80 and f["soil_moisture"] >= 55
        ),
        "conclusion": {"risk": "Root Rot", "level": "High", "action": "Improve drainage; apply fungicide"},
        "certainty": 86,
        "explanation": "Very high humidity (>80%) and wet soil (≥55%) promote root rot pathogens."
    },
    {
        "id": "PD-03", "module": "pest_disease", "priority": 2,
        "conditions": lambda f: (
            f["humidity"] >= 75 and f["temperature"] >= 14 and f["temperature"] <= 22
        ),
        "conclusion": {"risk": "Powdery Mildew", "level": "High", "action": "Apply sulphur-based fungicide"},
        "certainty": 84,
        "explanation": "High humidity (≥75%) with cool temperatures (14–22°C) strongly favours powdery mildew."
    },
    {
        "id": "PD-04", "module": "pest_disease", "priority": 3,
        "conditions": lambda f: (
            f["humidity"] >= 60 and f["rainfall"] >= 15 and f["temperature"] >= 18
        ),
        "conclusion": {"risk": "Fungal Disease", "level": "Moderate", "action": "Monitor; apply preventive fungicide"},
        "certainty": 71,
        "explanation": "Moderate humidity (≥60%) with some rainfall and warm temps indicate moderate fungal risk."
    },

    # ── BACTERIAL DISEASE ────────────────────────────────────────────────
    {
        "id": "PD-05", "module": "pest_disease", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 24 and f["humidity"] >= 65 and f["rainfall"] >= 10
        ),
        "conclusion": {"risk": "Bacterial Blight", "level": "Moderate-High", "action": "Apply copper-based bactericide"},
        "certainty": 79,
        "explanation": "Warm (≥24°C), humid (≥65%) wet conditions favour bacterial blight spread."
    },
    {
        "id": "PD-06", "module": "pest_disease", "priority": 3,
        "conditions": lambda f: (
            f["temperature"] >= 26 and f["humidity"] >= 70 and f["wind_speed"] > 12
        ),
        "conclusion": {"risk": "Bacterial Wilt", "level": "Moderate", "action": "Monitor; remove infected plants"},
        "certainty": 73,
        "explanation": "Hot humid windy conditions facilitate bacterial wilt transmission by insects."
    },

    # ── INSECTS ──────────────────────────────────────────────────────────
    {
        "id": "PD-07", "module": "pest_disease", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] > 28 and f["humidity"] < 45
        ),
        "conclusion": {"risk": "Aphid / Whitefly Infestation", "level": "High", "action": "Apply insecticide; install sticky traps"},
        "certainty": 85,
        "explanation": "Hot (>28°C) and dry (humidity <45%) weather triggers aphid and whitefly outbreaks."
    },
    {
        "id": "PD-08", "module": "pest_disease", "priority": 3,
        "conditions": lambda f: (
            f["temperature"] > 26 and f["humidity"] < 50 and f["wind_speed"] < 12
        ),
        "conclusion": {"risk": "Spider Mite Infestation", "level": "High", "action": "Apply miticide; raise humidity around plants"},
        "certainty": 82,
        "explanation": "Warm, dry, calm conditions (>26°C, humidity <50%) are optimal for spider mites."
    },
    {
        "id": "PD-09", "module": "pest_disease", "priority": 1,
        "conditions": lambda f: (
            f["temperature"] >= 26 and f["rainfall"] >= 15 and
            f["wind_speed"] > 18 and f["season"] in ["Kharif", "Summer"]
        ),
        "conclusion": {"risk": "Locust / Armyworm", "level": "High", "action": "Alert authorities; spray biopesticide"},
        "certainty": 87,
        "explanation": "Warm temperatures (≥26°C), rainfall (≥15 mm), and strong winds (>18 km/h) in Kharif/Summer indicate locust risk."
    },

    # ── LEAF BLIGHT ───────────────────────────────────────────────────────
    {
        "id": "PD-10", "module": "pest_disease", "priority": 2,
        "conditions": lambda f: (
            f["temperature"] >= 22 and f["humidity"] >= 75 and
            f["rainfall"] >= 20 and f["soil_moisture"] >= 50
        ),
        "conclusion": {"risk": "Leaf Blight", "level": "High", "action": "Apply fungicide; reduce canopy wetness"},
        "certainty": 90,
        "explanation": "Warm (≥22°C), very humid (≥75%) conditions with rain (≥20 mm) and wet soil trigger leaf blight."
    },

    # ── NEMATODES ─────────────────────────────────────────────────────────
    {
        "id": "PD-11", "module": "pest_disease", "priority": 3,
        "conditions": lambda f: (
            f["soil_moisture"] >= 35 and f["temperature"] >= 20 and
            f["soil_type"] in ["Sandy", "Sandy Loam"]
        ),
        "conclusion": {"risk": "Nematode Infestation", "level": "Moderate", "action": "Apply nematicide; practise crop rotation"},
        "certainty": 69,
        "explanation": "Moist sandy soils (≥35%) at moderate warmth (≥20°C) favour root-knot nematodes."
    },

    # ── LOW RISK FALLBACK ─────────────────────────────────────────────────
    {
        "id": "PD-12", "module": "pest_disease", "priority": 5,
        "conditions": lambda f: True,
        "conclusion": {"risk": "None Detected", "level": "Low", "action": "Routine monitoring sufficient"},
        "certainty": 60,
        "explanation": "Current conditions do not trigger any specific pest or disease alert; continue routine scouting."
    },
]
