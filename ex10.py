import requests

# Dicionário simplificado para mapear bairros -> zonas de SP
# (pode ser expandido conforme a necessidade)
zonas_sp = {
    "Norte": ["Santana", "Tucuruvi", "Casa Verde", "Vila Maria", "Jaçanã", "Mandaqui", "Freguesia do Ó", "Brasilândia"],
    "Sul": ["Santo Amaro", "Jabaquara", "Campo Limpo", "Capão Redondo", "Socorro", "Cidade Dutra", "Grajaú"],
    "Leste": ["Itaquera", "São Mateus", "Itaim Paulista", "Aricanduva", "São Miguel Paulista", "Penha", "Ermelino Matarazzo"],
    "Oeste": ["Lapa", "Butantã", "Pinheiros", "Jaguaré", "Perdizes", "Raposo Tavares"],
    "Centro": ["Sé", "República", "Bela Vista", "Consolação", "Liberdade", "Bom Retiro", "Cambuci"]
}

def identificar_zona(bairro):
    """Retorna a zona de SP com base no bairro."""
    for zona, bairros in zonas_sp.items():
        for b in bairros:
            if b.lower() in bairro.lower():
                return zona
    return None

def main():
    cep = input("Digite o CEP de destino (apenas números ou no formato 00000-000): ").strip()

    url = f"https://viacep.com.br/ws/{cep}/json/"
    resposta = requests.get(url)

    if resposta.status_code != 200:
        print("❌ Erro ao acessar a API ViaCEP.")
        return

    dados = resposta.json()

    if "erro" in dados:
        print("❌ CEP não encontrado!")
        return

    bairro = dados.get("bairro", "Não informado")
    cidade = dados.get("localidade", "")
    uf = dados.get("uf", "")

    print(f"\n📍 Bairro: {bairro}, Cidade: {cidade} - {uf}")

    if cidade.lower() == "são paulo" and uf == "SP":
        zona = identificar_zona(bairro)
        if zona:
            print(f"➡ Zona {zona} de São Paulo.")
        else:
            print("➡ Bairro localizado em São Paulo, mas não identificado na base de zonas.")
    else:
        print("➡ Destino fora da capital (Grande São Paulo ou outra cidade).")

if __name__ == "__main__":
    main()
