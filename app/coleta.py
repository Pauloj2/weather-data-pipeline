"""
Coleta de dados climáticos da API Open-Meteo.

Consulta os dados meteorológicos atuais da cidade de Patrocínio - MG,
processa a resposta JSON e grava (acrescentando) os resultados em um
arquivo CSV dentro da pasta compartilhada via volume Docker.
"""

import os
import sys
from datetime import datetime, timezone, timedelta

import requests
import pandas as pd

# Coordenadas geográficas de Patrocínio - Minas Gerais
LATITUDE = -18.9441
LONGITUDE = -46.9925
CIDADE = "Patrocínio"
ESTADO = "MG"

# Fuso horário de Brasília (UTC-3)
FUSO_BRASILIA = timezone(timedelta(hours=-3))

# Caminho de saída do CSV (mapeado para a pasta "dados" do host via volume)
PASTA_DADOS = os.environ.get("PASTA_DADOS", "/dados")
ARQUIVO_CSV = os.path.join(PASTA_DADOS, "clima.csv")

URL_API = "https://api.open-meteo.com/v1/forecast"


def consultar_api() -> dict:
    """Realiza a requisição HTTP para a API Open-Meteo e retorna o JSON."""
    parametros = {
        "latitude": LATITUDE,
        "longitude": LONGITUDE,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "wind_speed_10m",
            "surface_pressure",
        ],
        "timezone": "America/Sao_Paulo",
    }

    print(f"Consultando API Open-Meteo para {CIDADE} - {ESTADO}...")
    resposta = requests.get(URL_API, params=parametros, timeout=30)
    resposta.raise_for_status()
    return resposta.json()


def processar_dados(json_resposta: dict) -> dict:
    """Extrai e organiza os campos relevantes da resposta JSON."""
    atual = json_resposta.get("current", {})

    registro = {
        "data_hora": datetime.now(FUSO_BRASILIA).strftime("%Y-%m-%d %H:%M:%S"),
        "cidade": f"{CIDADE} - {ESTADO}",
        "temperatura_c": atual.get("temperature_2m"),
        "umidade_pct": atual.get("relative_humidity_2m"),
        "vento_kmh": atual.get("wind_speed_10m"),
        "pressao_hpa": atual.get("surface_pressure"),
    }
    return registro


def salvar_csv(registro: dict) -> None:
    """Salva o registro no CSV, acrescentando ao histórico se já existir."""
    os.makedirs(PASTA_DADOS, exist_ok=True)

    df_novo = pd.DataFrame([registro])

    if os.path.exists(ARQUIVO_CSV):
        # Acrescenta sem reescrever o cabeçalho (mantém histórico)
        df_novo.to_csv(
            ARQUIVO_CSV,
            mode="a",
            header=False,
            index=False,
            encoding="utf-8-sig",
        )
        print(f"Registro acrescentado ao arquivo existente: {ARQUIVO_CSV}")
    else:
        df_novo.to_csv(
            ARQUIVO_CSV,
            mode="w",
            header=True,
            index=False,
            encoding="utf-8-sig",
        )
        print(f"Arquivo CSV criado: {ARQUIVO_CSV}")


def main() -> int:
    try:
        json_resposta = consultar_api()
        registro = processar_dados(json_resposta)

        print("Dados coletados:")
        for chave, valor in registro.items():
            print(f"  {chave}: {valor}")

        salvar_csv(registro)
        print("Coleta concluída com sucesso.")
        return 0
    except requests.RequestException as erro:
        print(f"Erro ao consultar a API: {erro}", file=sys.stderr)
        return 1
    except Exception as erro:  # noqa: BLE001
        print(f"Erro inesperado: {erro}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
