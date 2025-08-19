salario = 1000.00  # salário inicial em 1995
ano_inicial = 1995
ano_atual = 2025  # você pode trocar pelo ano que quiser

percentual = 0.015  # 1,5% em 1996

for ano in range(ano_inicial + 1, ano_atual + 1):
    salario += salario * percentual
    percentual *= 2  # a partir de 1997, o aumento dobra a cada ano

print(f"Salário em {ano_atual}: R$ {salario:.2f}")
