from abc import ABC, abstractmethod
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from bvs.data import load_clean_stats

# --- 1. STRATEGY PATTERN ---
class ProductionTimeStrategy(ABC):
    @abstractmethod
    def generate_time(self, mean: float, std: float) -> float:
        pass

class BvsMonteCarloSimulation(ProductionTimeStrategy):
    def generate_time(self, mean: float, std: float) -> float:
        return float(max(0.5, np.random.normal(mean, std)))

# --- 2. BASE CRANE ---
class BaseCrane(ABC):
    def __init__(self, crane_type: str):
        self.crane_type = crane_type
        self.simulation_strategy = BvsMonteCarloSimulation() # Strateji Enjeksiyonu

    @abstractmethod
    def get_component_dependency_tree(self) -> dict:
        pass

    def _simulate_single_unit(self, _=None) -> float:
        stats = load_clean_stats(self.crane_type)
        # Temel işleme süresi (Fonksiyonel veri katmanından gelen filtrelenmiş gün değeri)
        base_production_time = self.simulation_strategy.generate_time(stats["mean_days"], stats["std_days"])
        
        # GEREKSİNİM 4: ÖZYİNELEME (RECURSION)
        # Öncül-Ardıl hiyerarşisindeki derinliği recursive olarak tarayıp montaj risk gecikmesini ekler
        dep_tree = self.get_component_dependency_tree()
        hierarchy_delay = self._resolve_tree_delay_recursive(dep_tree)
        
        return base_production_time + hierarchy_delay

    def _resolve_tree_delay_recursive(self, node: dict) -> float:
        if not node or "predecessors" not in node or not node["predecessors"]:
            return 0.1 # Base Case: Öncülü olmayan en temel ilk işlem düğümü
        
        # Kendini tekrar çağırarak alt dalların (öncüllerin) üretim kuyruğunu çözer
        return 0.25 + sum(self._resolve_tree_delay_recursive(child) for child in node["predecessors"])

    # GEREKSİNİM 3: CONCURRENCY (EŞZAMANLILIK)
    def simulate_batch_parallel(self, count: int) -> list:
        with ThreadPoolExecutor() as executor:
            # Her bir vinç üretimi birbirinden bağımsız thread'lerde paralel çalışır
            results = list(executor.map(self._simulate_single_unit, range(count)))
        return results

# --- OOP: GERÇEK ÜRÜN SINIFLARI ---
class MonorailCrane(BaseCrane):
    """B1M41 Monoray Vinç """
    def __init__(self):
        super().__init__("monorail")

    def get_component_dependency_tree(self) -> dict:
        # Tablodaki Tambur, Şase ve Mil grubu bağımlılık ağacı (Boya/Montaj elenmiş hali)
        return {
            "component": "Monoray Gövde",
            "predecessors": [
                {"component": "Tambur Grubu", "predecessors": []},
                {"component": "Şase Grubu", "predecessors": [{"component": "Nesting Kesim", "predecessors": []}]}
            ]
        }

class TrolleyCrane(BaseCrane):
    """B1A41  Arabalı Vinç"""
    def __init__(self):
        super().__init__("trolley")

    def get_component_dependency_tree(self) -> dict:
        # Tablodaki Ağır Araba Şasisi, Tambur ve Bağlantı grubu bağımlılık ağacı
        return {
            "component": "Araba Ağır Şasi Grubu",
            "predecessors": [
                {"component": "Araba Tambur Grubu", "predecessors": []},
                {"component": "Ara Bağlantı Grubu", "predecessors": []},
                {"component": "Araba Başlık Grubu", "predecessors": [{"component": "Dik İşleme", "predecessors": []}]}
            ]
        }

# --- 3. FACTORY PATTERN ---
class CraneFactory:
    @staticmethod
    def create_crane(crane_type: str) -> BaseCrane:
        c_type = crane_type.lower()
        if c_type in ["monorail", "b1m41"]:
            return MonorailCrane()
        elif c_type in ["trolley", "b1a41"]:
            return TrolleyCrane()
        raise ValueError(f"BVS stoklarında bu vinç tipi bulunamadı: {crane_type}")