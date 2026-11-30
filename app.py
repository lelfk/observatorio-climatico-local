from pathlib import Path

import duckdb
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
BANCO = ROOT / "dados" / "observatorio.duckdb"


def carregar_dados():
    consultas = [
        consulta.strip()
        for consulta in (ROOT / "consultas.sql").read_text(encoding="utf-8").split(";")
        if consulta.strip()
    ]
    with duckdb.connect(str(BANCO), read_only=True) as conexao:
        serie = conexao.execute("SELECT * FROM clima_diario ORDER BY data").df()
        resultados = [conexao.execute(consulta).df() for consulta in consultas]
    return serie, resultados


def formatar(valor, unidade):
    if pd.isna(valor):
        return "Não disponível"
    return f"{valor:.1f}".replace(".", ",") + f" {unidade}"


st.set_page_config(page_title="Observatório Climático Local", layout="wide")
st.title("Observatório Climático Local")
st.caption("Ipiranga, São Paulo/SP | 01 a 30/09/2026 | America/Sao_Paulo")

if not BANCO.exists():
    st.error("Banco não encontrado. Execute coleta.py e banco.py.")
    st.stop()

serie, (maximas, chuva, temperatura) = carregar_dados()
chuva = chuva.iloc[0]
temperatura = temperatura.iloc[0]
total = len(serie)

colunas = st.columns(3)
maior = maximas["maior_temperatura_c"].iloc[0] if not maximas.empty else None
colunas[0].metric("Maior máxima", formatar(maior, "°C"))
if not maximas.empty:
    datas = pd.to_datetime(maximas["data"]).dt.strftime("%d/%m/%Y")
    colunas[0].caption(", ".join(datas))
colunas[1].metric("Chuva acumulada", formatar(chuva["precipitacao_total_mm"], "mm"))
colunas[1].caption(f'{chuva["dias_com_chuva"]} dias com chuva · {chuva["dias_com_dado"]}/{total} dias com dados')
colunas[2].metric("Temperatura média aproximada", formatar(temperatura["temperatura_media_aproximada_c"], "°C"))
colunas[2].caption(f'{temperatura["dias_validos"]}/{total} dias com pares válidos')

if chuva["dias_com_dado"] < total:
    st.warning("A precipitação acumulada é parcial devido a dados ausentes.")

tabela = serie[["data", "temperatura_min_c", "temperatura_max_c", "precipitacao_mm"]].rename(
    columns={
        "data": "Data",
        "temperatura_min_c": "Mínima (°C)",
        "temperatura_max_c": "Máxima (°C)",
        "precipitacao_mm": "Precipitação (mm)",
    }
)
tabela["Data"] = pd.to_datetime(tabela["Data"])
esquerda, direita = st.columns(2)
esquerda.subheader("Temperaturas mínima e máxima")
esquerda.line_chart(tabela, x="Data", y=["Mínima (°C)", "Máxima (°C)"])
direita.subheader("Precipitação diária")
direita.bar_chart(tabela, x="Data", y="Precipitação (mm)")

st.subheader("Registros diários")
st.dataframe(tabela, hide_index=True, column_config={"Data": st.column_config.DateColumn(format="DD/MM/YYYY")})
st.caption(f"Registros: {total} | Valores ausentes: {int(tabela.isna().sum().sum())}. Ausência não equivale a zero.")
st.markdown("Fonte: [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api).")
st.info("Dados modelados ou de reanálise, sem comprovação de medição por estação local. O período de 30 dias não caracteriza tendências climáticas de longo prazo. A média térmica é aproximada e os dados históricos não constituem previsão.")
