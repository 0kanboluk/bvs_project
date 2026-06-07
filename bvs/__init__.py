from bvs.core import CraneFactory
from bvs.data import process_results_pipeline
from bvs.utils import write_simulation_log

def monorail(production_count: int) -> list:
    crane_estimator = CraneFactory.create_crane("monorail")
    
    raw_days = crane_estimator.simulate_batch_parallel(production_count)
    
    formatted_report = process_results_pipeline(raw_days)
    
    write_simulation_log("test_monorail.txt", formatted_report)
    
    return formatted_report

def trolley(production_count: int) -> list:
    crane_estimator = CraneFactory.create_crane("trolley")
    raw_days = crane_estimator.simulate_batch_parallel(production_count)
    formatted_report = process_results_pipeline(raw_days)
    write_simulation_log("test_trolley.txt", formatted_report)
    return formatted_report

__all__ = ["monorail", "trolley"]