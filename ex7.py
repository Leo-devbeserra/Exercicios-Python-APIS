valores = []

print("Digite os valores numéricos (digite -1 para encerrar):")

while True:
    num = int(input("> "))
    if num == -1:
        break
    valores.append(num)

# Verificações e cálculos
qtd = len(valores)
soma = sum(valores)
media = soma / qtd if qtd > 0 else 0
acima_media = sum(1 for v in valores if v > media)

# Saídas
print("\n===== RESULTADOS =====")
print(f"Quantidade de valores lidos: {qtd}")
print("Valores na ordem informada:", " ".join(map(str, valores)))
print("Valores na ordem inversa: ", " ".join(map(str, valores[::-1])))
print(f"Soma dos valores: {soma}")
print(f"Média dos valores: {media:.2f}")
print(f"Quantidade de valores acima da média: {acima_media}")
