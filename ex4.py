'''4. Desenvolver um programa para verificar a nota dos alunos em uma prova com 10
questões. O programa deve seguir os seguintes passos:
• Perguntar ao aluno a resposta de cada uma das 10 questões.
• Comparar as respostas fornecidas pelo aluno com o gabarito da prova.
• Calcular o total de acertos, atribuindo 1 ponto para cada resposta correta.
• Após cada aluno utilizar o sistema, perguntar se outro aluno deseja fazer a prova.
Após todos os alunos terem respondido, o programa deve informar:
• O maior e o menor número de acertos entre os alunos.
• O total de alunos que utilizaram o sistema.
• A média das notas da turma.'''


gabarito = ["A", "B", "C", "D", "E", "A", "B", "C", "D", "E"]


maior = 0
menor = 10 
total_alunos = 0
soma_notas = 0

while True:
    print("\n--- Prova com 10 questões ---")
    respostas = []

    for i in range(10):
        resp = input(f"Digite a resposta da questão {i+1} (A/B/C/D/E): ").upper()
        while resp not in ["A", "B", "C", "D", "E"]:
            resp = input("Resposta inválida! Digite apenas A, B, C, D ou E: ").upper()
        respostas.append(resp)

    
    acertos = 0
    for i in range(10):
        if respostas[i] == gabarito[i]:
            acertos += 1

    print(f"\nVocê acertou {acertos} questões.")

    
    if acertos > maior:
        maior = acertos
    if acertos < menor:
        menor = acertos
    total_alunos += 1
    soma_notas += acertos

    
    continuar = input("\nOutro aluno vai fazer a prova? (S/N): ").upper()
    if continuar == "N":
        break

media = soma_notas / total_alunos if total_alunos > 0 else 0
print("\n--- Resultado Final da Turma ---")
print(f"Maior número de acertos: {maior}")
print(f"Menor número de acertos: {menor}")
print(f"Total de alunos: {total_alunos}")
print(f"Média da turma: {media:.2f}")
