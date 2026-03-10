
# * Atividade 1 
'''def cubo():
    x = float(input('Digite um número: '))
    return x ** 3
print(cubo())'''

# * Atividade 2
'''def troca():
    x = int(input('Digite x: '))
    y = int(input('Digite y: '))
    return y, x
print(troca())'''

# * Atividade 3
'''def sinal():
    n = int(input('Digite: '))
    if n > 0:
        return "Positivo"
    elif n < 0:
        return "Negativo"
    elif n == 0:
        return "Zero"
print(sinal())'''

# * Atividade 3.1
'''def sinal():
    if n > 0:
        return "Positivo"
    elif n < 0:
        return "Negativo"
    elif n == 0:
        return "Zero"
n = int(input('Digite um número inteiro: '))
print(sinal())'''

# * Atividade 4
'''def metade(r):
    return r / 2
print(metade(5))
'''
# ! Atividade 4.1

# * Atividade 5
'''def media(x,y,z):
    return (x + y + z)/3
print(media(1,2,3))'''
# * Atividade 5.1
'''def calc_media(x,y,z):
    return (x + y + z)/3
def processar_alunos():
    while True:
        nome = input('Nome do aluno: ').strip().upper() # Tirar quaisquer espaços em branco e capitalizar
        if nome == 'FIM':
            print('Encerrando...')
            break
        try:
            n1 = float(input('Digite a 1º nota: '))
            n2 = float(input('Digite a 2º nota: '))
            n3 = float(input('Digite a 3º nota: '))
            print(f'A média de {nome} é {calc_media(n1, n2, n3):.2f}')
        except ValueError:
            print('Erro! Digite valores numéricos para as notas')
processar_alunos()'''
'''if __name__ == '__main__':
    processar_alunos()'''
# * Atividade 6
'''def aumento(v, a):
    return v + (v * (a/100))
print(aumento(100, 10))'''
# * Atividade 6.1
'''def aumento(salario, k):
    return salario + (salario * (k/100))
k = float(input('Digite a taxa de aumento (%): '))
matricula = -1
while matricula != 0:
    matricula = int(input('Digite a matrícula: '))
    if matricula == 0:
        print('Pesquisa encerrada!')
        break
    nome = input('Digite o nome do funcionário: ')
    salario = float(input('Digite o salário: '))
    print(f'Matrícula: {matricula} Nome: {nome} Salário velho: {salario} Salário novo: {aumento(salario, k)}')'''






