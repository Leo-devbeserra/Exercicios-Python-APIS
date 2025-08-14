precoG = 5.99
precoA = 3.99

res = int(input('Informe 1 para Gasolina ou 2 para Álcool: '))

if res == 1:
    litros = float(input('Quantos litros de gasolina deseja colocar? '))
    if litros <= 20:
        preco_final = precoG * 0.97 * litros  
    else:
        preco_final = precoG * 0.95 * litros  
    print(f'O preço a pagar pela gasolina é de R${preco_final:.2f}.')

elif res == 2:
    litros = float(input('Quantos litros de álcool deseja colocar? '))
    if litros <= 20:
        preco_final = precoA * 0.96 * litros  
    else:
        preco_final = precoA * 0.94 * litros  
    print(f'O preço a pagar pelo álcool é de R${preco_final:.2f}.')

else:
    print("Opção inválida!")
