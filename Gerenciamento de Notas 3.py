
def calcular_media(nota_1, nota_2, nota_3):
    media = (nota_1 + nota_2 + nota_3)/3
    if media >= 7.0:
        return media, "Aprovado"
    elif media >= 5 and media <= 6.9:
        return media, "Recuperação"
    elif media < 5:
        return media, "Reprovado"

def adicionar_notas():
    marcador = 1
    while True:
        nota_1, nota_2, nota_3 = map(float, input(f'Digite as notas do {marcador}º aluno separadas por espaço: ').split())
        marcador += 1
        nota_1, nota_2, nota_3 = calcular_media()
        resposta = input('Deseja adicionar mais notas? (S) - Sim ou (N) - Não: ').upper()
        if resposta == 'S':
            continue
        elif resposta == 'N':
            break
    return nota_1, nota_2, nota_3

adicionar_notas()