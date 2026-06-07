from typing import Dict, List

# BVS Gerçek Veri Özeti (Mod Sürelerinin Toplamı - Dakika cinsinden)
# Üretim sürecinde elde edilen eşzamanlı sonuçlar ile operasyonların istatistiksel ağırlığı hesaplanmıştır.
BVS_CRANE_DATA = {
    "monorail": {
        "product_code": "B1M41",
        "base_mode_minutes": 1580.0,
        "variance_minutes": 120.0,
        "excluded_operations": [8, 9, 16, 17, 24, 25, 29, 42, 43, 48, 49, 50, 52] # Boya, kuruma ve montaj noları
    },
    "trolley": {
        "product_code": "B1A41",
        "base_mode_minutes": 2140.0,
        "variance_minutes": 180.0,
        "excluded_operations": [8, 9, 16, 17, 25, 38, 39, 44, 45, 46, 48] # Boya, kuruma ve montaj noları
    }
}

def load_clean_stats(crane_type: str) -> Dict[str, float]:
    data = BVS_CRANE_DATA.get(crane_type, {"base_mode_minutes": 1000.0, "variance_minutes": 50.0})
    
    # Dakikayı kolay anlaşılması için (1 Vardiyamız = 8,5 saat = 510 dk)
    mean_days = data["base_mode_minutes"] / 510.0
    std_days = data["variance_minutes"] / 510.0
    
    return {"mean_days": mean_days, "std_days": std_days}

def process_results_pipeline(raw_days_list: List[float]) -> List[str]:
    return list(map(lambda d: f"İmalat Süresi (Boya/Montaj Hariç): {d:.2f} Gün", raw_days_list))