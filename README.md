# Analítica de Contratación Pública en Antioquia (Datos Abiertos + BigQuery + Docker)

Pipeline de ingeniería de datos que ingesta registros reales del portal oficial **Datos Abiertos Colombia (`datos.gov.co` / SECOP)**, los limpia con Python/Pandas, los carga en **Google Cloud BigQuery** y expone un tablero ejecutivo en **Flask + Docker** con el ranking de las 15 entidades públicas por monto contratado.

## Arquitectura y Stack
* **Extracción y Limpieza:** Python 3.11 (`urllib`, `pandas`) consumiendo la API abierta de `datos.gov.co`.
* **Data Warehouse y SQL:** Google Cloud BigQuery (`SUM`, `AVG`, `COUNT`, `GROUP BY`, `ORDER BY`).
* **Contenedor:** Docker y Flask.

## Demostración en Vivo

![Top 15 Entidades por Contratación en Antioquia](demo-datos-gobierno.png)
