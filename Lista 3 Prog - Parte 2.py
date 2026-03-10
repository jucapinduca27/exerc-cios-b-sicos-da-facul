
# TODO = 31, 32, 35, 41, 42, 43

# * Atividade 28
'''produto_pares = 1
while produto_pares > 0:
    n = int(input('Digite um número: '))
    if n != 0:
        if n % 2 == 0:
            produto_pares *= n
        elif n < 0:
            print('Digite um número positivo!')
    else: 
        break
print(f'O produto dos números pares é {produto_pares}')'''

# * Atividade 29
'''soma = 0 
qntd = 0
pstv = 0
ngtv = 0
while True: # ! Forma melhor de entrar no loop? 
    x = int(input('Digite um número: '))
    if x > 0:
        pstv += 1
    elif x < 0:
        ngtv += 1
    else: 
        break
    soma += x
    qntd += 1
pstv_cent = (pstv/qntd) * 100
ngtv_cent = (ngtv/qntd) * 100
print(f'A média dos números é de {(soma/qntd):.2f}')
print(f'{ngtv} eram negativos, correspondendo a {ngtv_cent:.2f}% do total')
print(f'{pstv} eram positivos, correspondendo a {pstv_cent:.2f}% do total')'''

# * Atividade 30
'''soma = 0 
qntd = 0
soma_pares = 0
pares = 0
impares = 0
while True: # ! Forma melhor de entrar no loop?
    x = int(input('Digite um número: '))
    if x == 0:
        break
    elif x % 2 == 0:
        pares += 1
        soma_pares += x
    else: 
        impares += 1
    soma += x
    qntd += 1

print(f'Dos {qntd} números lidos, {impares} são impares e {pares} são pares.')
print(f'A média geral é de {(soma/qntd):.2f}')
print(f'A média entre os números pares é de {(soma_pares/pares)}')'''

# * Atividade 33
'''n = int(input('Quantidade de valores a serem lidos: ')) # Quantidade de números a serem lidos pelo loop
i = 0 # Contador do 1º Loop que lê "n" números
while i < n:
    x = int(input('Digite um valor: ')) # Input dos números a serem calculados o fatorial
    j = x # Contador do 2º Loop
    f = 1 # Fatorial inicia em 1, elemento neutro da multiplicação
    while j > 1: 
        f *= j
        j -= 1
    print(f'Valor lido: {x} \nSeu fatorial {x}! = {f}')
    i += 1'''

# * Atividade 34
'''m = None # ! Forma melhor de entrar no loop? 
while m != 0:
    m = int(input('\nDigite um valor: '))
    if m % 2 == 0:
        i = 1
        div_par = 0
        while i <= m:
            if m % i == 0:
                div_par += 1
            i += 1
        print(f'{m} é par e possui {div_par} divisores')
    elif m % 2 == 1 and m < 10:
        j = m
        f = 1
        while j > 1:
            f *= j
            j -= 1
        print(f'{m} é ímpar e menor que 10. Seu fatorial é {m}! = {f}')
    elif m % 2 == 1 and m >= 10:
        k = 1
        while k <= m:
            print(f'{k}', end=' ')
            k += 1
    '''
# * Atividade 36
'''i = 0
maior = 0
menor = 0
soma = 0
while i < 10:
    x = int(input('Digite um valor: '))
    while x < 0: # ! Condição pra ser inteiro?
        print('Digite um número inteiro e positivo!')
        x = int(input('Digite um valor: '))
    if i == 0:
        maior = x
        menor = x
    else:
        if x > maior:
            maior = x
        if x < menor:
            menor = x
    i += 1
    soma += x
print(f'A média dos númeors é {(soma/i):.2f}')
print(f'O maior número é o {maior}')
print(f'O menor número é o {menor}')'''

# * Atividade 37
'''i = 0 
maior_altura = 0
menor_altura = 0
mais_baixo = 0
mais_alto  = 0
while i < 5:
    aluno, altura = map(int, input('Digite o nº do aluno e sua altura em (cm): ').split(' '))
    if i == 0:
        maior_altura = altura
        menor_altura = altura
    else:
        if altura < menor_altura:
            menor_altura = altura
            mais_baixo = aluno
        if altura > maior_altura:
            maior_altura = altura
            mais_alto = aluno
    i += 1
print(f'O maior aluno é o de nº {mais_alto} e altura {maior_altura} cm')
print(f'O menor aluno é o de nº {mais_baixo} e altura {menor_altura} cm')'''

# * Atividade 38
'''qtd_pessoas = 0
qtd_mulheres = 0
soma_alt_m = 0
soma_alt_t = 0
maior_altura = 0
menor_altura = 0
while qtd_pessoas < 10:
    altura, sexo = map(str, input('Digite a altura em (cm) e o sexo (M) - Masculino ou (F) - Feminino: ').split(' '))
    altura = int(altura)
    sexo = sexo.upper()
    if qtd_pessoas == 0:
        maior_altura = altura
        menor_altura = altura
    elif altura > maior_altura:
            maior_altura = altura
    elif altura < menor_altura:
            menor_altura = altura
    if sexo == 'F':
        soma_alt_m += altura
        qtd_mulheres += 1
    soma_alt_t += altura
    qtd_pessoas += 1
print(f'Há {qtd_pessoas} pessoas na turma e a média de altura é {(soma_alt_t/qtd_pessoas):.2f} cm')
print(f'Há {qtd_mulheres} mulheres na turma, e a média de altura é {(soma_alt_m/qtd_mulheres):.2f} cm')
print(f'A maior altura da turma é de {maior_altura} cm e a menor altura é de {menor_altura}')'''

# * Atividade 39
'''qtd_pessoas = 0
total_salario = 0
qtd_mulheres_mil = 0
maior_idade = 0
menor_idade = 0
while qtd_pessoas < 5: # ! Sem considerar erros na digitação do sexo
    idade, salario, sexo = map(str, input('Digite a idade, salário e sexo (M) ou (F): ').split(','))
    idade = int(idade)
    salario = float(salario)
    sexo = str(sexo.upper())
    if qtd_pessoas == 0:
        maior_idade = idade
        menor_idade = idade
    if sexo == 'F' and salario <= 1000:
        qtd_mulheres_mil += 1
    elif idade > maior_idade:
        maior_idade = idade
    elif idade < menor_idade:
        menor_idade = idade
    qtd_pessoas += 1
    total_salario += salario
print(f'A maior e menor idade, respectivamente: {maior_idade} e {menor_idade}')
print(f'A média salarial do grupo estudado: R${(total_salario/qtd_pessoas):.2f}')
print(f'A quantidade de mulheres que ganham até R$1000: {qtd_mulheres_mil}')
'''
# * Atividade 40
'''qtd_pessoas = 0
maior_idade = 0
qtd_mclov = 0
while qtd_pessoas < 5: # ! Sem considerar erros de digitação 
    print(f'\n-----Dados da {qtd_pessoas + 1}º pessoa-----\n')
    sexo   = input('Sexo: (M)-Masculino/(F)-Feminino: ').upper()
    idade  = int(input('Digite a idade: '))
    if idade == -1:
        print('Pesquisa encerrada')
        break
    elif qtd_pessoas == 0:
        maior_idade = idade
    elif idade > maior_idade:
        maior_idade = idade
    cabelo = input('Cor do cabelo - (L) - Loiro - (C) - Castanho - (P) - Preto: ').upper()
    olhos  = input('Cor dos olhos - (A) - Azul  - (C) - Castanho - (V) - Verde:  ').upper()
    if sexo == 'F' and idade >= 18 and idade <= 35:
        if cabelo == 'L' and olhos == 'V':
            qtd_mclov += 1
    qtd_pessoas += 1
print(f'Maior idade: {maior_idade}')
print(f'Mulheres entre 18 e 35 anos com cabelos loiros e olhos verdes: {qtd_mclov}')'''
# * Atividade 44
x = 1 # ! Não mostra o 8128
while x <= 10000:
    soma_div = 0
    j = 1 # Porque 1 é divisor de todos os números
    while j < x:
        if x % j == 0:
            soma_div += j
        j += 1
    if soma_div == x:
        print(f'{x} é um número perfeito')
    x += 1


# * Atividade 31
# * Atividade 32
# * Atividade 35
# * Atividade 41
# * Atividade 42
# ! n é primo se n > 1 e não é divisível por nenhum número no range (2,n)
n = 92
b = 1428
while n < b:
    #n = int(input('Digite: '))
    if n <= 1:
        print('Não é primo')
    else:
        div = 2
        is_primo = True
        while div * div <= n:
            if n % div == 0 :
                is_primo = False
                break
            div += 1

        if is_primo:
            print(f'{n} É primo')
        #else:
            #print(f'{n} Não é primo') # ! PRECISO MOSTRAR OS DIVISORES DOS Q N SÃO PRIMOS
    n +=  1 # ! Preciso da multiplicação deles pra fazer a 43
# * Atividade 43

        
