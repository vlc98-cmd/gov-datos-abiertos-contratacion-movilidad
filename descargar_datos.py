import urllib.request
import pandas as pd

url = "https://www.datos.gov.co/resource/jbjy-vk9h.csv?$where=departamento='Antioquia'&$limit=500"

print("Descargando 500 registros reales de contratacion publica en Antioquia desde datos.gov.co...")
urllib.request.urlretrieve(url, "contratacion_antioquia.csv")

df = pd.read_csv("contratacion_antioquia.csv")
columnas = [
    "nombre_entidad",
    "tipo_de_contrato",
    "estado_contrato",
    "valor_del_contrato",
    "fecha_de_firma"
]
df_limpio = df[columnas].dropna(subset=["nombre_entidad", "valor_del_contrato"])
df_limpio["valor_del_contrato"] = pd.to_numeric(df_limpio["valor_del_contrato"], errors="coerce").fillna(0)
df_limpio.to_csv("contratacion_limpia.csv", index=False)

print(f"Listo: {len(df_limpio)} contratos limpios guardados en contratacion_limpia.csv")