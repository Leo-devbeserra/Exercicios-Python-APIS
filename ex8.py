import requests

def obter_dados_pais(nome_pais):
    url = f"https://restcountries.com/v3.1/name/{nome_pais}"
    resposta = requests.get(url)
    if resposta.status_code != 200:
        print("País não encontrado ou erro na requisição.")
        return None

    dados = resposta.json()[0]  # primeiro resultado

    # Extrair informações principais
    nome = dados.get("name", {}).get("common", "—")
    idiomas = ", ".join(dados.get("languages", {}).values()) or "—"
    regiao = dados.get("region", "—")
    subregiao = dados.get("subregion", "—")
    capital = ", ".join(dados.get("capital", ["—"]))

    # Moeda (pode haver múltiplas)
    moedas = dados.get("currencies", {})
    moeda = next(iter(moedas.values())) if moedas else {}
    moeda_codigo = next(iter(moedas.keys()), "—")
    moeda_nome = moeda.get("name", "—")
    moeda_simbolo = moeda.get("symbol", "—")

    # Fronteiras
    fronteiras = ", ".join(dados.get("borders", [])) or "Nenhuma"

    return {
        "nome": nome,
        "idiomas": idiomas,
        "regiao": regiao,
        "subregiao": subregiao,
        "capital": capital,
        "moeda_codigo": moeda_codigo,
        "moeda_nome": moeda_nome,
        "moeda_simbolo": moeda_simbolo,
        "fronteiras": fronteiras
    }

def main():
    nome = input("Digite o nome do país (ex: brazil, italy...): ").strip()
    info = obter_dados_pais(nome.lower())

    if not info:
        return

    print("\n--- Dados do país consultado ---")
    print(f"Nome: {info['nome']}")
    print(f"Idioma(s): {info['idiomas']}")
    print(f"Região: {info['regiao']}")
    print(f"Sub-região: {info['subregiao']}")
    print(f"Capital: {info['capital']}")
    print("\n--- Moeda ---")
    print(f"Código: {info['moeda_codigo']}")
    print(f"Nome: {info['moeda_nome']}")
    print(f"Símbolo: {info['moeda_simbolo']}")
    print("\n--- Fronteiras ---")
    print(info['fronteiras'])

if __name__ == "__main__":
    main()