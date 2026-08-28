import requests

# Open-Meteo: API pública de clima, gratuita e sem necessidade de chave/cadastro.
# Documentação: https://open-meteo.com/en/docs
URL_BASE = "https://api.open-meteo.com/v1/forecast"


def buscar_clima_atual(latitude, longitude):
    """
    Consulta o clima atual para uma coordenada geográfica.

    Recebe latitude/longitude (números) e devolve um dicionário com os dados,
    ou None se a coordenada for inválida ou a API falhar.
    """
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,precipitation,wind_speed_10m,relative_humidity_2m",
        "timezone": "auto",
    }

    try:
        resposta = requests.get(URL_BASE, params=params, timeout=10)
        resposta.raise_for_status()  # lança erro se o status HTTP não for 200
    except requests.exceptions.RequestException as erro:
        # Cobre tanto falta de internet quanto erro retornado pela API
        print(f"[clima] Não foi possível consultar a API: {erro}")
        return None

    dados = resposta.json()
    atual = dados.get("current")
    if atual is None:
        return None

    return {
        "temperatura_c": atual.get("temperature_2m"),
        "precipitacao_mm": atual.get("precipitation"),
        "vento_kmh": atual.get("wind_speed_10m"),
        "umidade_pct": atual.get("relative_humidity_2m"),
    }


def clima_por_talhao(talhao):
    """
    Recebe uma linha de talhão (sqlite3.Row, como as retornadas por listar_talhoes())
    e devolve o clima atual daquele ponto, usando a latitude/longitude cadastradas.

    Devolve None se o talhão não tiver coordenadas cadastradas ou se a API falhar.
    """
    latitude = talhao["latitude"]
    longitude = talhao["longitude"]

    if latitude is None or longitude is None:
        return None

    return buscar_clima_atual(latitude, longitude)


def avaliar_risco_climatico(clima):
    """
    Recebe o dicionário retornado por buscar_clima_atual/clima_por_talhao e
    devolve uma lista de alertas simples com base em limiares básicos.

    Isso é só um ponto de partida — os limiares (3°C, 10mm) são arbitrários
    e podem ser ajustados depois conforme a cultura/região.
    """
    if clima is None:
        return []

    alertas = []

    if clima["temperatura_c"] is not None and clima["temperatura_c"] <= 3:
        alertas.append("Risco de geada (temperatura baixa)")

    if clima["precipitacao_mm"] is not None and clima["precipitacao_mm"] >= 10:
        alertas.append("Chuva forte no momento")

    if clima["vento_kmh"] is not None and clima["vento_kmh"] >= 40:
        alertas.append("Vento forte (cuidado com pulverização/aplicações)")

    return alertas
