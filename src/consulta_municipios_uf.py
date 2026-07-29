import requests


def consulta_municipios(uf: str) -> list[dict] | None:
    """Consulta os municípios de uma UF e devolve uma lista ou None se falhar."""
    url = f"https://servicodados.ibge.gov.br/api/v1/localidades/estados/{uf}/municipios"

    try:
        resposta = requests.get(url, timeout=10)
        resposta.raise_for_status()
        return resposta.json()

    except requests.exceptions.Timeout:
        print(f"[erro] Demorou demais para (UF={uf})")
        return None

    except requests.exceptions.ConnectionError:
        print("[erro] Sem conexão ou servidor fora do ar")
        return None

    except requests.exceptions.HTTPError as erro:
        print(f"[erro] HTTP {resposta.status_code}: {erro}")
        return None


if __name__ == "__main__":
    uf = input("Digite a UF: ").strip().upper()
    dados = consulta_municipios(uf)

    if dados:
        for municipio in dados:
            print(f'Município - {municipio["nome"]} Região -')
