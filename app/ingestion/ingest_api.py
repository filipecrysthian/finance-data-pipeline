import requests
import pandas as pd
from pathlib import Path

API_KEY = "H4RBX0RBOK76ZG7E"
BASE_URL = "https://www.alphavantage.co/query"


def buscar_cotacoes_diarias(symbol: str) -> pd.DataFrame:
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "apikey": API_KEY,
        "outputsize": "compact"
    }

    # Requisições para API
    response = requests.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    data = response.json()

    if "Error Message" in data:
        raise ValueError(f"Erro na API para {symbol}: {data['Error Message']}")
    if "Note" in data:
        raise ValueError(f"Limite da API atingido: {data['Note']}")
    if "Time Series (Daily)" not in data:
        raise ValueError(f"Resposta inesperada para {symbol}: {data}")

    ts = data['Time Series (Daily)']

    df = (
        pd.DataFrame.from_dict(ts, orient="index")
        .reset_index()
        .rename(columns={
            "index": "data",
            "1. open": "abertura",
            "2. high": "maxima",
            "3. low": "minimo",
            "4. close": "fechamento",
            "5. volume": "volume"

        })
    )
    df["symbol"] = symbol
    return df

def salvar_raw(df: pd.DataFrame,symbol: str):
    pasta = Path("data/raw")
    pasta.mkdir(parents=True,exist_ok=True)
    caminho = pasta/ f"{symbol.lower()}_raw.csv"
    df.to_csv(caminho, index=False)
    print(f"Arquivo salvo em: {caminho}")


if __name__ =="__main__":
    symbol = "IBM"
    df = buscar_cotacoes_diarias(symbol)
    salvar_raw(df, symbol)
    print(df.head())


