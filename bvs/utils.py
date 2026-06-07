from typing import List

def write_simulation_log(filename: str, report_lines: List[str]) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.write("==================================================\n")
        file.write("      BÜLBÜLOĞLU VİNÇ SİSTEMLERİ (BVS) A.Ş.       \n")
        file.write("     İMALAT SİMÜLASYONU VE TEST ÇIKTI RAPORU      \n")
        file.write("==================================================\n\n")
        for index, line in enumerate(report_lines, 1):
            file.write(f"Sipariş SIRA NO #{index:03d} -> {line}\n")
        file.write("\n==================================================\n")
        file.write("Rapor Durumu: BAŞARILI (Boya/Montaj Filtresi Aktif)\n")