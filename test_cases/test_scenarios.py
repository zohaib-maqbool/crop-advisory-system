"""
Test Scenarios — Weather Crop Advisory Expert System
=====================================================
Run:  python -m test_cases.test_scenarios
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from inference_engine.engine import run_inference

SCENARIOS = [
    # 1
    {"name": "Ideal Kharif Farming",
     "facts": dict(temperature=26, humidity=62, rainfall=30, wind_speed=10,
                   soil_moisture=45, season="Kharif", soil_type="Loamy",
                   forecast="Partly Cloudy", crop_type="Rice")},
    # 2
    {"name": "Drought / Extreme Heat",
     "facts": dict(temperature=44, humidity=14, rainfall=0, wind_speed=28,
                   soil_moisture=7, season="Summer", soil_type="Sandy",
                   forecast="Sunny", crop_type="General")},
    # 3
    {"name": "Flood / Waterlogged",
     "facts": dict(temperature=29, humidity=93, rainfall=230, wind_speed=18,
                   soil_moisture=95, season="Kharif", soil_type="Clay",
                   forecast="Heavy Rain", crop_type="Rice")},
    # 4
    {"name": "Fungal Disease Risk",
     "facts": dict(temperature=24, humidity=90, rainfall=40, wind_speed=6,
                   soil_moisture=68, season="Kharif", soil_type="Loamy",
                   forecast="Cloudy", crop_type="Rice")},
    # 5
    {"name": "Storm Warning",
     "facts": dict(temperature=31, humidity=80, rainfall=12, wind_speed=72,
                   soil_moisture=48, season="Kharif", soil_type="Loamy",
                   forecast="Thunderstorm", crop_type="Cotton")},
    # 6
    {"name": "Wheat Rabi Season",
     "facts": dict(temperature=17, humidity=52, rainfall=22, wind_speed=11,
                   soil_moisture=36, season="Rabi", soil_type="Sandy Loam",
                   forecast="Clear", crop_type="Wheat")},
    # 7
    {"name": "Cotton Kharif",
     "facts": dict(temperature=33, humidity=60, rainfall=58, wind_speed=15,
                   soil_moisture=44, season="Kharif", soil_type="Black Cotton",
                   forecast="Partly Cloudy", crop_type="Cotton")},
    # 8
    {"name": "Pest-Aphid Outbreak (Hot & Dry)",
     "facts": dict(temperature=38, humidity=28, rainfall=2, wind_speed=8,
                   soil_moisture=18, season="Summer", soil_type="Sandy Loam",
                   forecast="Sunny", crop_type="Maize")},
    # 9
    {"name": "Locust / Armyworm Risk",
     "facts": dict(temperature=30, humidity=72, rainfall=25, wind_speed=35,
                   soil_moisture=50, season="Kharif", soil_type="Loamy",
                   forecast="Partly Cloudy", crop_type="Maize")},
    # 10
    {"name": "Rain Forecast – Delay Fertilizer",
     "facts": dict(temperature=26, humidity=75, rainfall=5, wind_speed=10,
                   soil_moisture=42, season="Kharif", soil_type="Loamy",
                   forecast="Rain", crop_type="Rice")},
    # 11
    {"name": "Ideal Harvest Window",
     "facts": dict(temperature=28, humidity=45, rainfall=2, wind_speed=12,
                   soil_moisture=35, season="Rabi", soil_type="Loamy",
                   forecast="Sunny", crop_type="Wheat")},
    # 12
    {"name": "Cold Rabi (Mustard/Barley)",
     "facts": dict(temperature=12, humidity=48, rainfall=18, wind_speed=9,
                   soil_moisture=34, season="Rabi", soil_type="Sandy Loam",
                   forecast="Clear", crop_type="Mustard")},
    # 13
    {"name": "Sugarcane Summer",
     "facts": dict(temperature=34, humidity=70, rainfall=80, wind_speed=12,
                   soil_moisture=58, season="Summer", soil_type="Clay",
                   forecast="Partly Cloudy", crop_type="Sugarcane")},
    # 14
    {"name": "Powdery Mildew Risk",
     "facts": dict(temperature=18, humidity=85, rainfall=8, wind_speed=5,
                   soil_moisture=40, season="Rabi", soil_type="Loamy",
                   forecast="Cloudy", crop_type="Wheat")},
    # 15
    {"name": "Bacterial Blight Risk",
     "facts": dict(temperature=28, humidity=78, rainfall=20, wind_speed=18,
                   soil_moisture=55, season="Kharif", soil_type="Loamy",
                   forecast="Cloudy", crop_type="Rice")},
    # 16
    {"name": "Moderate Irrigation Needed",
     "facts": dict(temperature=32, humidity=45, rainfall=8, wind_speed=14,
                   soil_moisture=30, season="Kharif", soil_type="Sandy Loam",
                   forecast="Sunny", crop_type="Maize")},
    # 17
    {"name": "No Irrigation (Rain Just Fell)",
     "facts": dict(temperature=25, humidity=80, rainfall=60, wind_speed=10,
                   soil_moisture=72, season="Kharif", soil_type="Loamy",
                   forecast="Partly Cloudy", crop_type="Rice")},
    # 18
    {"name": "Sorghum Drought Tolerance",
     "facts": dict(temperature=38, humidity=32, rainfall=15, wind_speed=20,
                   soil_moisture=20, season="Kharif", soil_type="Sandy",
                   forecast="Hot", crop_type="General")},
    # 19
    {"name": "Groundnut Sandy Soil",
     "facts": dict(temperature=30, humidity=58, rainfall=55, wind_speed=11,
                   soil_moisture=42, season="Kharif", soil_type="Sandy",
                   forecast="Partly Cloudy", crop_type="Groundnut")},
    # 20
    {"name": "High Wind Harvest Delay",
     "facts": dict(temperature=27, humidity=52, rainfall=3, wind_speed=48,
                   soil_moisture=32, season="Rabi", soil_type="Loamy",
                   forecast="Clear", crop_type="Wheat")},
]


def run_all():
    print("=" * 70)
    print("  WEATHER CROP ADVISORY EXPERT SYSTEM — TEST SCENARIOS")
    print("=" * 70)
    for i, sc in enumerate(SCENARIOS, 1):
        result = run_inference(sc["facts"])
        print(f"\n[{i:02d}] {sc['name']}")
        print(f"     Risk: {result['risk_level']} | Rules fired: {len(result['fired_rules'])} | Avg certainty: {result['avg_certainty']}%")
        for mod, data in result["summaries"].items():
            print(f"     [{mod[:4].upper()}] {data['result']} ({data.get('certainty',0)}%)")
    print("\n" + "=" * 70)
    print(f"  All {len(SCENARIOS)} scenarios completed successfully.")
    print("=" * 70)


if __name__ == "__main__":
    run_all()
