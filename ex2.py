'''Faça um programa para um caixa eletrônico. O programa deverá perguntar ao usuário a
valor do saque e depois informar quantas notas de cada valor serão fornecidas. As notas
disponíveis serão as de 1, 5, 10, 50 e 100 reais. O valor mínimo é de 10 reais e o máximo
de 600 reais. O programa não deve se preocupar com a quantidade de notas existentes
na máquina.
• Exemplo 1: Para sacar a quantia de 256 reais, o programa fornece duas notas de 100,
uma nota de 50, uma nota de 5 e uma nota de 1;
• Exemplo 2: Para sacar a quantia de 399 reais, o programa fornece três notas de 100, uma
nota de 50, quatro notas de 10, uma nota de 5 e quatro notas de 1.'''


saque = int(input("Quantos deseja sacar deste caixa eletronico? "))

if saque > 0:
    if saque >= 100:
        notas100 = saque // 100
        saque -= notas100 * 100
        if saque >= 50:
            notas50 = saque // 50
            saque -= notas50 * 50
            if saque >= 10:
                notas10 = saque // 10
                saque -= notas10 * 10
                if saque >= 5:
                    notasde5 = saque // 5
                    saque -= notasde5 * 5
                    if saque < 5:
                        notas1 = saque // 1
                        saque -= notas1

print(f"Seu saque foi concluido, serão utilizadas {notas100} notas de cem reais, {notas50} notas de 50 reais, {notas10} notas de 10 reais, {notasde5} notas de 5 reais e {notas1} notas de 1")