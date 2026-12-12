from google.cloud import bigquery
from flask import Flask, render_template_string

app = Flask(__name__)
client = bigquery.Client()

QUERY = """
SELECT
  nombre_entidad,
  COUNT(*) AS total_contratos,
  ROUND(SUM(valor_del_contrato) / 1000000, 2) AS monto_total_millones_cop,
  ROUND(AVG(valor_del_contrato) / 1000000, 2) AS promedio_por_contrato_millones
FROM `portafolio-datos-gcp-telem.gov_datos_abiertos.contratacion_antioquia`
GROUP BY nombre_entidad
ORDER BY monto_total_millones_cop DESC
LIMIT 15
"""

@app.route("/")
def index():
    df = client.query(QUERY).to_dataframe()
    tabla_html = df.to_html(index=False, classes="table")
    return render_template_string("""
    <style>
      body { font-family: Arial, sans-serif; margin: 40px; background: #f4f6f9; }
      h2 { color: #1b4f72; }
      table { border-collapse: collapse; width: 100%; max-width: 980px; background: white; box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
      th, td { border: 1px solid #dee2e6; padding: 11px 14px; text-align: left; font-size: 14px; }
      th { background-color: #1b4f72; color: white; }
      tr:nth-child(even) { background-color: #f8f9fa; }
    </style>
    <h2>Top 15 Entidades por Monto de Contratación en Antioquia (Datos Abiertos + BigQuery)</h2>
    <p>Fuente: Portal Datos Abiertos Colombia (datos.gov.co) procesado en Google Cloud BigQuery y Docker</p>
    {{ tabla | safe }}
    """, tabla=tabla_html)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
    