        
# TODO: 18, 19, 20, 24

# * Atividade 1
'''a = int(input('Digite um valor: '))
b = int(input('Digite outro valor: '))
while a > b:
    a = int(input('Digite um valor: '))
    b = int(input('Digite outro valor: '))
else:
    escolha = input('N - Normal\nP - Pares\nI - ímpares\nM - Ímpares múltiplos de 3\nEscolha: ').upper() 
    if escolha == 'N':
        i = a
        while i <= b:
            print(i)
            i += 1
    elif escolha == 'P':
        i = a
        while i <= b:
            if i % 2 == 0:
                print(i)
            i += 1
    elif escolha == 'I':
        i = a
        while i <= b:
            if i % 2 == 1:
                print(i)
            i += 1
    elif escolha == 'M':
        i = a
        while i <= b:
            if i % 2 == 1 and i % 3 == 0:
                print(i)
            i += 1
    else:
        print('Escolha inválida')'''

# * Atividade 2
'''n = int(input('Quantidade de números a serem lidos: ')) # ! Como ler os números primeiro e depois printá-los?
i = 1
while i <= n:
    x = int(input(f'Digite o {i}º número: '))
    i += 1
    print(3 * x)'''

# * Atividade 3
'''n = int(input('Quantidade de números a serem lidos: '))
i = 0 
while i < n:
    x = float(input('Digite um número: '))
    if x > 0:
        print(f'Positivo')
    elif x == 0:
        print(f'Elemento neutro')
    else:
        print('Negativo')
    i += 1'''

# * Atividade 4
'''n = int(input('Quantidade de números a serem lidos: '))
while n <= 0:
    print('Digite um valor positivo para n!')
    n = int(input('Quantidade de números a serem lidos: '))    
i = 0
negativos = 0
while i < n:
    x = float(input('Digite um número: '))
    if x < 0:
        negativos += 1
    i += 1
print(f'{negativos} números são negativos')'''

# * Atividade 5
'''soma = 0 # soma dos números inicia em zero # ! Como fazer sem Try Except
contador = 0 # contador da quantidade de números inicia em zero
while True: # enquanto tudo aqui embaixo for verdade
    try: # tente
        n = int(input('Digite um número: ')) # input dos números
        if n < 0: # se for negativo, pare
            break
        else: # senão, soma os números e conta a quantidade
            soma += n
            contador += 1
    except ValueError: # caso a entrada seja string ou float ou boolean sla?
        print('Valor inválido. Digite um valor inteiro')
if contador > 0: # se contador for zero, não da pra dividir a soma por ele
    media = soma / contador # cálculo da média aritmética
    print(f'A média aritmética dos números digitados é {media:.2f}') 
else:
    print('Nenhum número não-negativo foi digitado')'''

# * Atividade 6
'''soma = 0
contador = 0 
while True:
    try:
        n = int(input('Digite um número: '))
        if n == 0:
            break
        else:
            if n % 2 == 0:
                soma += n
                contador += 1
    except: # ! Precisa do ValueError?
        print('Valor inválido. Digite um número inteiro')
if contador > 0:
    media_pares = soma / contador
    print(f'A média do(s) {contador} número(s) par(es) digitado(s) é {media_pares:.2f}')
else:
    print('Nenhum número par foi digitado.')'''

# * Atividade 7 - Listas
'''numeros = []
contador = 0
while contador < 10:
    try:
        n = int(input('Digite um número: '))
        numeros.append(n)
        contador += 1
    except: 
        print('Valor inválido! Digite um número inteiro.')
maior = max(numeros)
menor = min(numeros)
print(f'O maior número digitado foi {maior} e o menor foi {menor}')'''

# * Atividade 7 - Condicionais
'''i = 0
maior = None
menor = None
while i < 5:
    n = int(input('Digite um número: '))
    if i == 0:
        maior = n
        menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    i += 1
print(maior, menor)
'''
# * Atividade 8
'''n = int(input('Quantidade de números a serem lidos: ')) # Quantos números vão ser lidos # ! Como fazer sem lista?
while n < 3: # Enquanto a quantidade for menor que 3, repete a mensagem
    print('ERRO! Digite um valor maior ou igual a 3')
    n = int(input('Quantidade de números a serem lidos: '))
else: # Quando n >= 3
    lista = [] # Vamos guardar os números lidos aqui
    i = 0 # Contador
    while i < n:
        x = int(input(f'Digite o {i+1}º número:  ')) # Input dos números
        lista.append(x) # Adicionando input na lista a cada laço
        i += 1 # Incremento a cada laço
maior = max(lista) # Removendo o maior número da lista
menor = min(lista) # Removendo o menor número da lista
lista.remove(maior) # ! Da pra otimizar, se eu não mostrar quais foram removidos
lista.remove(menor) # ! Ai removeria o max(lista) e min(lista) de uma vez só
media = sum(lista) / n
print(f'O maior e o menor valor dos números foram removidos {maior} e {menor}.')
print(f'A média então fica {media:.2f}')'''

# * Atividade 9
'''x = int(input('Digite um número: '))
n = int(input('Digite a quantidade de números a serem lidos: '))
i = 0
while i < n:
    y = int(input(f'Digite o {i+1}º número: '))
    if y == x:
        frase = (f'x = {x} aparece na {i + 1}º posição')
    i += 1
print(frase)'''

# * Atividade 10
'''nome = input('Qual o seu nome?: ')
n_provas = int(input('Quantas provas você fez?: '))
i = 0
soma =  0
while i < n_provas:
    nota = float(input(f'Nota da {i+1}º prova: '))
    i += 1
    soma += nota
print(f'Olá, {nome}! Sua média é {(soma/n_provas):.2f}')'''

# * Atividade 11
'''import time
a = -100 # º C
b =  100 # º C
while a <= b:
    print(f' {a} º C', end='')
    fahr = ((9/5) * (a)) + 32
    print(f' {fahr} º F')
    time.sleep(1)
    a += 5
'''

# * Atividade 12
'''import math 
pi = round(math.pi, 10)
raio = float(input('Informe o raio "r" do círculo: '))
area = pi * (raio ** 2)
print(f'Área = {area:.2f} u.a')
while True:
    resposta = input('Deseja calcular mais áreas?: ').upper()
    if resposta == 'S':
        pi = round(math.pi, 10)
        raio = float(input('Informe o raio "r" do círculo: '))
        area = pi * (raio ** 2)
        print(f'Área = {area:.2f} u.a')
    elif resposta == 'N':
        print('Programa encerrado......')
        break
    else:
        print('Caractere inválido! Digite (S) - Sim ou (N) - Não')
        resposta = input('Deseja calcular mais áreas?: ').upper()'''

# * Atividade 13-a
'''import time # ! Mal otimizado, mas ok
n = 1
d = 1
soma = 0
while n <= 99:
    s = n / d
    print(f'({n}/{d})\n +')
    time.sleep(0.5)
    n += 2
    d += 1
    soma += s
print(f'\n = {soma:.2f}')
'''
# * Atividade 13-b
'''n = 2 # ! Formatação?
d = 50
i = 1
soma = n/d
while d >= 1:
    s = n / d
    n *= 2
    d -= 1
    i += 1
    soma += s
print(f's = {soma:.2f}')
'''
# * Atividade 14
'''n = int(input('Digite: '))
i = 1
s = 1
while i <= n:
    print(f'{i}', end=' ')
    i += 1
    s = s * (i-1)
print(f'Produto = {s}')
'''
# * Atividade 15
'''b = int(input('Base: '))
exp = int(input('Expoente: '))
i = 1
while i <= exp:
    pot = b ** i
    print(f'{b}^{i} = {pot}')
    i += 1'''

# * Atividade 16
'''n = int(input('Digite um número: '))
i = n
f = 1
while i > 1:
    f *= i 
    i -= 1
print(f'{n}! = {f}')'''

# * Atividade 17
''''import math 
numero = int(input('Digite um número: '))
contador = 1
soma = 1
while contador <= numero:
    soma += 1/(math.factorial(contador))
    contador += 1
print(f'S = {soma:.3f}')'''
# * Atividade 21
'''import time
renda_pessoa = 0 # Guarda a renda individual do entrevistado
total_pessoas= 0 # Soma o número total de entrevistados
total_rendas = 0 # Soma o número total de rendas da população
total_filhos = 0 # Soma o número total de filhos da população
renda_cem = 0    # Soma o número de pessoas com renda até R$100
contador = 0     # Conta os laços
maior_renda = 0  # Guarda o maior salário
while renda_pessoa >= 0:
    print(f'---Cadastro {contador + 1}º família---')
    renda_pessoa = float(input(f'Digite o  salário: '))
    if renda_pessoa >= 0:
        if renda_pessoa <= 100:
            renda_cem += 1
        elif renda_pessoa > maior_renda:
            maior_renda = renda_pessoa
        numero_filhos = int(input(f'Digite o nº de filhos: '))
        total_rendas += renda_pessoa
        total_pessoas += 1
        total_filhos += numero_filhos
        contador += 1
    else:
        time.sleep(0.5)
        print('O programa encerrado.')
        print(f'A média dos salários dos entrevistados: {(total_rendas/total_pessoas):.2f}')
        print(f'A média do número de filhos da população: {(total_filhos/total_pessoas):.2f}')
        print(f'Maior salário entrevistado: R${maior_renda}')
        print(f'Percentual de pessoas com renda até R$100: {((renda_cem/total_pessoas)*100):.2f}%')
        break'''

# * Atividade 22
'''import time
chico = 1.50
zeca = 1.10
i = 1
while zeca < chico:
    print(f'{i}º ano: Chico mede {chico:.3f}m e Zeca mede {zeca:.3f}m')
    #time.sleep(0.5)
    chico += 0.02
    zeca  += 0.03
    i += 1
else:
    print(f'Levou {i} anos para Zeca ser maior que Chico')'''

# * Atividade 23
"""
cand_1 = 0
cand_2 = 0
cand_3 = 0
cand_4 = 0
nulo   = 0
branco = 0
voto = None
while voto != 0:
    voto = int(input('''\n-----Opções de Voto-----\n
[1] - Candidato 1  
[2] - Candidato 2 
[3] - Candidato 3 
[4] - Candidato 4
[5] - Voto Nulo
[6] - Voto em Branco \n
Digite seu voto: ''')) 
    if voto < 0 or voto > 6:
        print(f'Opção de voto inválida!')
    elif voto == 1:
        cand_1 += 1
    elif voto == 2:
        cand_2 += 1
    elif voto == 3:
        cand_3 += 1
    elif voto == 4:
        cand_4 += 1
    elif voto == 5:
        nulo += 1
    elif voto == 6:
        branco += 1
print(f'''\n------Estatísitcas da Eleição------\n
Candidato 1:  {cand_1}
Candidato 2:  {cand_2}
Candidato 3:  {cand_3}
Candidato 4:  {cand_4}
Votos Nulos:  {nulo}
Voto Brancos: {branco}''')

"""
# * Atividade 25
'''i = 0
while i < 5:
    n = int(input('Digite um número:  '))
    j = 1
    while j <= n:
        print(f'{j} x {n} = {j*n}')
        j += 1
    i += 1'''
# * Atividade 26
'''a = 100
b = 200
while a < b:
    if a % 2 == 1:
        print(a)
    a += 1'''
# * Atividade 27
'''i = 0
while i < 5:
    a, b = map(int, input('Digite um par de valores (a,b): ').split(','))
    if a < b:
        j = a
        while j <= b:
            if j % 2 == 0: 
                print(j)
            j += 1
        i += 1
    else:
        print('"a" deve ser maior que "b"')'''


# * Atividade 18
# * Atividade 19
# * Atividade 20
# * Atividade 24



