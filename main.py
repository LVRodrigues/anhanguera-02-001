def coletar_notas():
    notas = []
    cont = 1

    print('Informe as notas do aluno, com valores de 0 à 10.')
    print('Pressione enter sem nota para iniciar os cálculos.')
    while True:
        try:
            nota = float(input(f'Informe a nota {cont}: '))
            if nota < 0 or nota > 10:
                print(f'Nota {nota} é inválida. Valor descartado.')
                continue
            notas.append(nota)
            cont += 1
        except ValueError:
            break
    return notas

def calcular_media(notas):
    print('Calculando a média...')
    sum = 0
    for nota in notas:
        sum += nota
    return sum / len(notas)


notas = coletar_notas()
media = calcular_media(notas)

print('')
print('Apresentar os resultados...')
print(f'As notas são: {notas}')
print(f'A média é...: {media}')
if media >= 7:
    print('Aluno aprovado!')
else:
    print('Aluno reprovado.')