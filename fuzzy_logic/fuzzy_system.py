"""
Fuzzy Logic Module
==================
Converts crisp numerical weather inputs into fuzzy linguistic categories.
This allows the expert system to reason with degrees of membership rather
than hard thresholds, making it more realistic and robust.
"""


class FuzzyMembership:
    """Computes membership degrees for a value in a fuzzy set using trapezoidal/triangular functions."""

    @staticmethod
    def trapezoid(x, a, b, c, d):
        """Trapezoidal membership function."""
        if x <= a or x >= d:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        elif b < x <= c:
            return 1.0
        else:
            return (d - x) / (d - c)

    @staticmethod
    def triangle(x, a, b, c):
        """Triangular membership function."""
        if x <= a or x >= c:
            return 0.0
        elif a < x <= b:
            return (x - a) / (b - a)
        else:
            return (c - x) / (c - b)


class FuzzyTemperature:
    """
    Fuzzy sets for temperature (°C):
      very_cold  : [<5, 5–10]
      cold       : [5–10, 15–20]
      cool       : [12–18, 20–25]
      moderate   : [18–25, 28–32]
      warm       : [28–35, 38–40]
      hot        : [35–40, >45]
      very_hot   : [42+]
    """

    def __init__(self, temp):
        self.value = temp
        fm = FuzzyMembership
        self.very_cold  = fm.trapezoid(temp, -10, -5, 5, 10)
        self.cold       = fm.trapezoid(temp,   5,  8, 12, 18)
        self.cool       = fm.trapezoid(temp,  12, 16, 20, 25)
        self.moderate   = fm.trapezoid(temp,  18, 22, 28, 33)
        self.warm       = fm.trapezoid(temp,  28, 31, 36, 40)
        self.hot        = fm.trapezoid(temp,  35, 38, 42, 46)
        self.very_hot   = fm.trapezoid(temp,  42, 45, 60, 65)

    def dominant(self):
        sets = {
            "very_cold": self.very_cold, "cold": self.cold,
            "cool": self.cool, "moderate": self.moderate,
            "warm": self.warm, "hot": self.hot, "very_hot": self.very_hot
        }
        return max(sets, key=sets.get)

    def to_dict(self):
        return {
            "value": self.value,
            "very_cold": round(self.very_cold, 3),
            "cold": round(self.cold, 3),
            "cool": round(self.cool, 3),
            "moderate": round(self.moderate, 3),
            "warm": round(self.warm, 3),
            "hot": round(self.hot, 3),
            "very_hot": round(self.very_hot, 3),
            "dominant": self.dominant()
        }


class FuzzyHumidity:
    """
    Fuzzy sets for relative humidity (%):
      very_dry   : [0–10]
      dry        : [5–30]
      moderate   : [25–55]
      humid      : [50–75]
      very_humid : [70–90]
      saturated  : [85–100]
    """

    def __init__(self, hum):
        self.value = hum
        fm = FuzzyMembership
        self.very_dry   = fm.trapezoid(hum,  0,  0, 10, 20)
        self.dry        = fm.trapezoid(hum,  5, 15, 25, 35)
        self.moderate   = fm.trapezoid(hum, 25, 35, 50, 60)
        self.humid      = fm.trapezoid(hum, 50, 60, 70, 80)
        self.very_humid = fm.trapezoid(hum, 70, 78, 85, 92)
        self.saturated  = fm.trapezoid(hum, 85, 90, 100, 100)

    def dominant(self):
        sets = {
            "very_dry": self.very_dry, "dry": self.dry,
            "moderate": self.moderate, "humid": self.humid,
            "very_humid": self.very_humid, "saturated": self.saturated
        }
        return max(sets, key=sets.get)

    def to_dict(self):
        return {
            "value": self.value,
            "very_dry": round(self.very_dry, 3),
            "dry": round(self.dry, 3),
            "moderate": round(self.moderate, 3),
            "humid": round(self.humid, 3),
            "very_humid": round(self.very_humid, 3),
            "saturated": round(self.saturated, 3),
            "dominant": self.dominant()
        }


class FuzzyRainfall:
    """
    Fuzzy sets for rainfall (mm):
      none       : [0–2]
      light      : [1–15]
      moderate   : [12–40]
      heavy      : [35–70]
      very_heavy : [65–100]
      extreme    : [90+]
    """

    def __init__(self, rain):
        self.value = rain
        fm = FuzzyMembership
        self.none       = fm.trapezoid(rain,  0,  0,  2,  5)
        self.light      = fm.trapezoid(rain,  1,  5, 12, 18)
        self.moderate   = fm.trapezoid(rain, 12, 20, 35, 45)
        self.heavy      = fm.trapezoid(rain, 35, 45, 60, 72)
        self.very_heavy = fm.trapezoid(rain, 65, 75, 85, 95)
        self.extreme    = fm.trapezoid(rain, 90, 100, 300, 400)

    def dominant(self):
        sets = {
            "none": self.none, "light": self.light,
            "moderate": self.moderate, "heavy": self.heavy,
            "very_heavy": self.very_heavy, "extreme": self.extreme
        }
        return max(sets, key=sets.get)

    def to_dict(self):
        return {
            "value": self.value,
            "none": round(self.none, 3),
            "light": round(self.light, 3),
            "moderate": round(self.moderate, 3),
            "heavy": round(self.heavy, 3),
            "very_heavy": round(self.very_heavy, 3),
            "extreme": round(self.extreme, 3),
            "dominant": self.dominant()
        }


class FuzzySoilMoisture:
    """
    Fuzzy sets for soil moisture (%):
      very_dry : [0–15]
      dry      : [10–30]
      moist    : [25–55]
      wet      : [50–75]
      very_wet : [70–100]
    """

    def __init__(self, sm):
        self.value = sm
        fm = FuzzyMembership
        self.very_dry = fm.trapezoid(sm,  0,  0, 10, 20)
        self.dry      = fm.trapezoid(sm, 10, 18, 28, 35)
        self.moist    = fm.trapezoid(sm, 25, 35, 50, 60)
        self.wet      = fm.trapezoid(sm, 50, 58, 68, 78)
        self.very_wet = fm.trapezoid(sm, 70, 80, 100, 100)

    def dominant(self):
        sets = {
            "very_dry": self.very_dry, "dry": self.dry,
            "moist": self.moist, "wet": self.wet, "very_wet": self.very_wet
        }
        return max(sets, key=sets.get)

    def to_dict(self):
        return {
            "value": self.value,
            "very_dry": round(self.very_dry, 3),
            "dry": round(self.dry, 3),
            "moist": round(self.moist, 3),
            "wet": round(self.wet, 3),
            "very_wet": round(self.very_wet, 3),
            "dominant": self.dominant()
        }


class FuzzyWindSpeed:
    """
    Fuzzy sets for wind speed (km/h):
      calm     : [0–10]
      light    : [8–20]
      moderate : [18–35]
      strong   : [30–55]
      storm    : [50+]
    """

    def __init__(self, ws):
        self.value = ws
        fm = FuzzyMembership
        self.calm     = fm.trapezoid(ws,  0,  0,  8, 14)
        self.light    = fm.trapezoid(ws,  8, 12, 18, 24)
        self.moderate = fm.trapezoid(ws, 18, 24, 32, 38)
        self.strong   = fm.trapezoid(ws, 30, 36, 48, 56)
        self.storm    = fm.trapezoid(ws, 50, 58, 200, 250)

    def dominant(self):
        sets = {
            "calm": self.calm, "light": self.light,
            "moderate": self.moderate, "strong": self.strong, "storm": self.storm
        }
        return max(sets, key=sets.get)

    def to_dict(self):
        return {
            "value": self.value,
            "calm": round(self.calm, 3),
            "light": round(self.light, 3),
            "moderate": round(self.moderate, 3),
            "strong": round(self.strong, 3),
            "storm": round(self.storm, 3),
            "dominant": self.dominant()
        }


class FuzzySystem:
    """
    Aggregates all fuzzy variables into a single fuzzified fact set
    that the inference engine can use for rule evaluation.
    """

    def __init__(self, temperature, humidity, rainfall, soil_moisture, wind_speed):
        self.temp_fuzzy  = FuzzyTemperature(temperature)
        self.hum_fuzzy   = FuzzyHumidity(humidity)
        self.rain_fuzzy  = FuzzyRainfall(rainfall)
        self.sm_fuzzy    = FuzzySoilMoisture(soil_moisture)
        self.wind_fuzzy  = FuzzyWindSpeed(wind_speed)

    def fuzzify(self):
        """Return a consolidated dictionary of all fuzzy memberships."""
        return {
            "temperature": self.temp_fuzzy.to_dict(),
            "humidity":    self.hum_fuzzy.to_dict(),
            "rainfall":    self.rain_fuzzy.to_dict(),
            "soil_moisture": self.sm_fuzzy.to_dict(),
            "wind_speed":  self.wind_fuzzy.to_dict()
        }

    def get_dominant_categories(self):
        """Return the dominant fuzzy category for each variable."""
        return {
            "temperature":    self.temp_fuzzy.dominant(),
            "humidity":       self.hum_fuzzy.dominant(),
            "rainfall":       self.rain_fuzzy.dominant(),
            "soil_moisture":  self.sm_fuzzy.dominant(),
            "wind_speed":     self.wind_fuzzy.dominant()
        }
