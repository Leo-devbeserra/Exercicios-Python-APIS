import requests

# Dicionário básico para traduzir siglas em nomes de moedas
nomes_moedas = {
    "USD": "dólares americanos",
    "EUR": "euros",
    "GBP": "libras esterlinas",
    "JPY": "ienes japoneses",
    "ARS": "pesos argentinos",
    "CNY": "yuans chineses",
    "CHF": "francos suíços"
}

def main():
    moeda = input("Digite a sigla da moeda desejada (ex: USD, EUR, GBP): ").upper()

    url = "https://api.exchangerate-api.com/v4/latest/BRL"
    resposta = requests.get(url)

    if resposta.status_code != 200:
        print("Erro ao acessar a API de cotações.")
        return

    dados = resposta.json()
    taxas = dados.get("rates", {})

    if moeda not in taxas:
        print("Moeda não encontrada na API.")
        return

    cotacao = taxas[moeda]
    nome_moeda = nomes_moedas.get(moeda, moeda)  # pega o nome, ou usa sigla se não conhecer

    print(f"\n💰 1 Real vale {cotacao:.2f} {nome_moeda}.")

if __name__ == "__main__":
    main()
