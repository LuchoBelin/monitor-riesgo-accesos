import pandas as pd

datos = {
    "timestamp": [
        "2026-12-01 08:15:00", "2026-12-01 08:16:10", "2026-12-01 03:12:45",
        "2026-12-01 03:12:47", "2026-12-01 03:12:49", "2026-12-01 03:12:51",
        "2026-12-01 10:05:00", None, "2026-12-01 14:22:10", "2026-12-01 23:55:00"
    ],
    "usuario": [
        "jperez", " mgarcia ", "admin", "ADMIN", "admin", "admin",
        "clopez", "rparedes", "jperez", "SOPORTE_TI"
    ],
    "ip_origen": [
        "192.168.1.15", "192.168.1.22", "45.33.22.11", "45.33.22.11",
        "45.33.22.11", "45.33.22.11", "192.168.1.30", "192.168.1.40",
        "192.168.1.15", "185.220.101.4"
    ],
    "estado": [
        "SUCCESS", "success", "FAILED", "failed", "FAILED", "FAILED",
        "SUCCESS", "FAILED", "ERROR_403", "SUCCESS"
    ],
    "area": [
        "Finanzas", "Contabilidad", "Sistemas", "Sistemas", "Sistemas",
        "Sistemas", None, "Logistica", "Finanzas", "Sistemas"
    ]
}

df = pd.DataFrame(datos)
df.to_csv("accesos_crudos.csv", index=False)
print("Archivo accesos_crudos.csv generado con éxito.")