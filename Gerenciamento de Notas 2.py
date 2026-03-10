var_global = ""

def add_notas(): # ! Adiciona as três notas, pra onde o return delas vai?
    nota1, nota2, nota3 = map(float, input('Digite as três notas separadas por espaço: ').split(' '))
    return nota1, nota2, nota3


def media_notas(n1, n2, n3): # ! Calcula a média das três notasn vindas do return?
    media = ((n1 + n2 + n3) / 3)
    return media


def exibir_resultado(aluno, media, novo_aluno = True): # ! Possui três parâmetros, nº aluno, sua média e condição pra novo aluno = V
    global var_global
    if novo_aluno: # ! A partir da média define a situação do aluno, vai acontecer enquanto a resposta for "S"
        if media >= 7.0:
            situ = "Aprovado"
        elif media >= 5.0 and media <= 6.9:
            situ = "Recuperação"
        elif media < 5.0:
            situ = "Reprovado"
        
        var_global += f"\n Aluno: {aluno} - Média: {media:.2f} - Situação: {situ}" # ! Concatenação de strings?
    else:
        print(f"{10*'*'} Resultados {10*'*'}", end=' ')
        print(var_global)


def main():
    aluno = 0 # ! Aluno inicia em 1
    resposta = 'S' # ! Condição V pra entrar no loop
    while resposta != 'N': # ! Só para de add aluno quando resposta for "N"
        n1, n2, n3 = add_notas() # Joga 3 notas na função add_notas
        media = media_notas(n1, n2, n3) # Calcula a média delas
        aluno += 1 # Conta mais um aluno
        exibir_resultado(aluno, media) 
        resposta = input('Quer adicionar notas de mais um aluno? [S] - Sim / [N] - Não: ').upper()
    exibir_resultado(aluno, media, False)

main()