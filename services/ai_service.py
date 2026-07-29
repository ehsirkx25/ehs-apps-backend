"""
Python AI Hazard Assessment & Energy Impact Analysis Service
"""

def analyze_hazard_and_energy(title: str, description: str, category_code: str) -> dict:
    text = (title + " " + description).lower()
    
    risk_level = "LOW"
    capa = "Lakukan inspeksi rutin dan tindak lanjuti sesuai SOP."
    energy_kwh = None
    co2_kg = None
    
    if any(k in text for k in ["kabel", "konslet", "bocoran oli", "patah", "kebakaran"]):
        risk_level = "HIGH"
        capa = "Segera LOTO (Lockout/Tagout), amankan lokasi, dan hubungi HSE Emergency Response."
    elif any(k in text for k in ["ac", "sensor", "lampu", "led", "listrik", "solar"]):
        risk_level = "LOW"
        capa = "Pasang timer / sensor otomatis dan evaluasi penghematan kWh bulanan."
        energy_kwh = 350.0
        co2_kg = 297.5
    elif any(k in text for k in ["sampah", "plastik", "kertas", "3r", "limbah"]):
        risk_level = "MEDIUM"
        capa = "Sediakan kontainer khusus B3 / TPS terpisah dan lakukan sosialisasi 3R."
        co2_kg = 85.0
        
    return {
        "risk_level": risk_level,
        "recommended_capa": capa,
        "estimated_energy_savings_kwh": energy_kwh,
        "estimated_co2_saved_kg": co2_kg
    }
