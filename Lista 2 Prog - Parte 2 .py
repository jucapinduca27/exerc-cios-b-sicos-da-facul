
# TODO: 36, 41
# * Atividade 26
'''vendas = float(input('Digite o valor de suas vendas brutas na última semana: '))
if vendas > 0  and vendas < 1000:
    comissão = vendas * 0.09
    sal = 200 + comissão
    print(f'Seu salário semanal de R$200, somado à comissão de 9% sobre as vendas fica R${sal:.2f}')
elif vendas > 0 and vendas >= 1000:
    comissão = vendas * 0.09
    sal = 200 + comissão + 800 # ! Tem comissão nesse caso?
    print(f'Você ganhou um bônus de R$800 pela meta de vendas atingida!')
    print(f'Seu salário semanal de R$200, somado ao bônus e à comissão de 9% sobre as vendas fica R${sal:.2f}')
else:
    print('Valor de vendas inválido!')'''
# * Atividade 27
"""
compra = float(input('Valor da compra em R$: '))
code = int(input('''\nCódigo das prestações:\n
[0] - 1  a 3  prestações
[1] - 4  a 7  prestações
[2] - 8  a 12 prestações
[3] - 13 a 20 prestações\n
Digite o código correspondente: '''))
if code == 0:
    print(f'De 1 a 3 prestações, a compra não possui juros, permanencendo R${compra}')
elif code == 1:
    juros = compra * (0.005)
    print(f'De 4 a 7 prestações, há um acréscimo de 0.5% e a compra fica R${compra + juros}')
elif code == 2:
    juros = compra * (0.015)
    print(f'De 8 a 12 prestações, há um acréscimo de 1.5% e a compra fica R${compra + juros}')
elif code == 3:
    juros = compra * (0.03)
    print(f'De 13 a 20 prestações, há um acréscimo de 3% e a compra fica R${compra + juros}')
else:
    print('Código Inválido')
"""
# * Atividade 28
'''h = float(input('Digite sua altura em metros: '))
s = input('Escolha seu gênero (M)-Masculino ou (F)-Feminino: ').title()
if s == 'M':
    kg_ideal = (72.7 * h) - 58
    print(f'Sendo do gênero masculino e com altura {h} cm, seu peso ideal é {kg_ideal:.2f} Kg')
if s == 'F':
    kg_ideal = (62.1 * h) - 44.7
    print(f'Sendo do gênero feminino e com a altura {h} cm, seu peso ideal é de {kg_ideal:.2f} Kg')'''
# * Atividade 29
'''media = float(input('Qual a sua média na disciplina?: '))
if media >= 0 and media <= 4.9:
    print('D')
elif media >= 5.0 and media <= 6.9:
    print('C')
elif media >= 7.0 and media <= 8.9:
    print('B')
elif media >= 9.0 and media <= 10.0:
    print('A')
else:
    print('Valor inválido')'''
# * Atividade 30
'''cpf = int(input('Digite seu CPF:'))
renda = float(input('Digite sua renda em R$:'))
dependentes = int(input('Digite o número de dependentes:'))
renda_salários = renda / 1518 # Valor de um salário mínimo
if renda_salários >= 0 and renda_salários < 2:
    print('Está isento do IR')
elif renda_salários >= 2 and renda_salários < 3:
    renda_desconto = renda - (renda * (dependentes * 0.05))
    imposto = renda_desconto * 0.05
    print(f'Seu imposto de renda é R${imposto}')
elif renda_salários >= 3 and renda_salários < 5:
    renda_desconto = renda - (renda * (dependentes * 0.05))
    imposto = renda_desconto * 0.10
    print(f'Seu imposto de renda é R${imposto}')
elif renda_salários >= 5 and renda_salários < 7:
    renda_desconto = renda - (renda * (dependentes * 0.05))
    imposto = renda_desconto * 0.15
    print(f'Seu imposto de renda é R${imposto}')
elif renda_salários >= 7:
    renda_desconto = renda - (renda * (dependentes * 0.05))
    imposto = renda_desconto * 0.20
    print(f'Seu imposto de renda é de R${imposto}')
else:
    print(f'O valor da renda R${renda} é inválido!')
'''
# * Atividade 31
'''mes_passd = float(input('Consumo de água no mês anterior (m^3): '))
mes_atual = float(input('Consumo de água no mês atual    (m^3): '))
consumo = (mes_atual - mes_passd)
if consumo >= 0 and consumo <= 10:
    tarifa = consumo * 0.69
    esgoto = tarifa * 0.025
    conta = 5 + tarifa + esgoto
    print(f'Sua conta de água é R${conta:.2f}')
elif consumo >= 11 and consumo <= 15:
    tarifa = consumo * 1.17
    esgoto = tarifa * 0.025
    conta = 5 + tarifa + esgoto
    print(f'Sua conta de água é R${conta:.2f}')
elif consumo >= 16 and consumo <= 25:
    tarifa = consumo * 1.48
    esgoto = tarifa * 0.025
    conta = 5 + tarifa + esgoto
    print(f'Sua conta de água é R${conta:.2f}')
elif consumo > 25:
    tarifa = consumo * 1.60
    esgoto = tarifa * 0.025
    conta = 5 + tarifa + esgoto
    print(f'Sua conta de água é R${conta:.2f}')
else:
    print('Valores inválidos')'''
# * Atividade 32
'''kwh1 = float(input('Consumo em KwH do mês passado: '))
kwh2 = float(input('Consumo em KwH do mês atual: '))
dif = kwh2 - kwh1
if dif >= 0 and dif <= 70:
    tarifa = dif * 0.09
    print(f'Sua tarifa é de R${tarifa:.2f}')
elif dif >= 71 and dif <= 150:
    tarifa = dif * 0.21
    print(f'Sua tarifa é de R${tarifa:.2f}')
elif dif >= 151 and dif <= 200:
    tarifa = dif * 0.23
    print(f'Sua tarifa é de R${tarifa:.2f}')
elif dif > 200:
    tarifa = dif * 0.26
    print(f'Sua tarifa é de R${tarifa:.2f}')
else:
    print('Valor inválido?')

# * Atividade 33
peso = float(input('Digite seu peso em (Kg): '))
altura = float(input('Digite sua altura em (m): '))
imc = peso / (altura ** 2)
print(f'Seu IMC é de {imc:.2f}')
if imc < 18.5:
    print('Abaixo do peso')
if imc >= 18.5 and imc < 25:
    print('Peso ideal')
if imc >= 25 and imc < 30:
    print('Acima do peso')
else:
    print('Obeso')
# * Atividade 34
indice = float(input('Qual é o índice de poluição?: '))
if indice >= 0.05 and indice <= 0.29:
    print('Índice de poluição aceitável')
elif indice >= 0.3 and indice <= 0.4:
    print('Suspensão das atividades do grupo 1')
elif indice > 0.4 and indice <= 0.5:
    print('Suspensão das atividades do grupo 1 e 2')
elif indice > 0.5:
    print('Suspensão das atividades de todos os grupos')
else:
    print('Valor inválido!')
# * Atividade 35
saldo_médio = float(input('Qual foi o seu saldo médio?: '))
if saldo_médio in range (0, 200):
    print('Nenhum crédito')
elif saldo_médio in range (201, 400):
    print('Tem direito a 20 créditos')
elif saldo_médio in range (401, 600):
    print('Tem direito a 30 créditos')
elif saldo_médio > 600:
    print('Tem direito a 40 créditos')
else:
    print('Valor inválido')
# * Atividade 36
nj1 = int(input('Número do jogador 1: '))
id1 = int(input('Idade do jogador 1: '))
al1 = float(input('Altura do jogaodor 1: '))
ps1 = float(input('Peso do jogador 1: '))
gl1 = int(input('Número de gols do jogador 1: '))
ap1 = int(input('Número de presenças do jogador 1: '))
pn1 = int(input('Penalidade em minutos do jogador: '))
aval_1 = (gl1 + ap1 + (pn1/4) + ((al1 + ps1)/5) - id1) * 0.8

nj2 = int(input('Número do jogador 2: '))
id2 = int(input('Idade  do jogador 2: '))
al2 = float(input('Altura do jogaodor 2: '))
ps2 = float(input('Peso do jogador 2: '))
gl2 = int(input('Número de gols do jogador 2: '))
ap2 = int(input('Número de presenças do jogador 2: '))
pn2 = int(input('Penalidade em minutos do jogador 2: '))
aval_2 = (gl2 + ap2 + (pn2/4) + ((al2 + ps2)/5) - id2) * 0.8

nj3 = int(input('Número do jogador 3: '))
id3 = int(input('Idade do jogador 3: '))
al3 = float(input('Altura do jogaodor 3: '))
ps3 = float(input('Peso do jogador 3: '))
gl3 = int(input('Número de gols do jogador 3: '))
ap3 = int(input('Número de presenças do jogador 3: '))
pn3 = int(input('Penalidade em minutos do jogador 3: '))
aval_3 = (gl3 + ap3 + (pn3/4) + ((al3 + ps3)/5) - id3) * 0.8

if aval_1 > aval_2 > aval_3:
        print(f'O jogador de número {nj1} possui a melhor avaliação: {aval_1}') 
        print(f'O jogador de número {nj3} possui a pior   avaliação: {aval_3}')
elif aval_2 > aval_1 > aval_3:
        print(f'O jogador de número {nj2} possui a melhor avaliação: {aval_2} ')
        print(f'O jogador de número {nj1} possui a pior   avaliação: {aval_1}')

# * Atividade 37
figura = str(input('Figuras: \n "q" - Quadrado \n "r" - Retângulo \n "t" - Triângulo \n "p" - Trapézio \n Escolha:  ')).capitalize()
if figura == 'Q':
    lado = float(input('Qual é o tamanho do lado L do quadrado?: '))
    area = lado ** 2
    print(f'A área do quadrado é {area:.2f} u.a')
elif figura == 'R':
    lado1 = float(input('Qual é a largura do retângulo?: '))
    lado2 = float(input('Qual é o comprimento do retângulo?: '))
    area = lado1 * lado2
    print(f'A área do retângulo é {area:.2f} u.a')
elif figura == 'T':
    a = float(input('Qual é o tamanho do primeiro lado?: '))
    b = float(input('Qual é o tamanho do segundo lado?: '))
    c = float(input('Qual é o tamanho do terceiro lado?: '))
    if a + b > c and b + c > a and c + a > b:
        s = (a + b + c) / 2
        area = (s * (s - a) * (s - b) * (s - c)) ** (0.5)
        print(f'A área do triângulo é {area:.2f} u.a')
    else:
        print('Triângulo impossível')
elif figura == 'P':
    base_menor = float(input('Qual é o tamanho da base menor?: '))
    base_maior = float(input('Qual é o tamanho da base maior?: '))
    altura_h = float(input('Qual é a altura?: '))
    area = (base_maior + base_menor) * (altura_h/2)
    print(f'A área do Trapézio é {area:.2f} u.a')
else:
    print('Figura inválida')
# * Atividade 38
code = int(input('Códigos dos Produtos: \n [1001] \n [1324] \n [6548] \n [987 ] \n [7623] \n Digite o código: '))
qntd = int(input('Quantidade comprada: '))
if code == 1001:
    valor = qntd * 5.32
    print(f'O valor a pagar é R${valor:.2f}')
elif code == 1324:
    valor = qntd * 6.45
    print(f'O valor a pagar é R${valor:.2f}')
elif code == 6548:
    valor = qntd * 2.37
    print(f'O valor a pagar é R${valor:.2f}')
elif code == 987:
    valor = qntd * 5.32
    print(f'O valor a pagar é R${valor:.2f}')
elif code == 7623:
    valor = qntd * 6.45
    print(f'O valor a pagar é R${valor:.2f} ')
else:
    print('Código inválido!')
# * Atividade 39
ipi = float(input('Qual a porcentagem IPI?: ')) # ! Tá serto?
code = int(input('Código dos produtos:\n [1] - Peça 1 \n [2] - Peça 2 \n Código: '))
if code == 1:
    vl1 = float(input('Valor da peça 1: '))
    un1 = int(input('Unidades da peça 1: '))
    preço1 = (vl1 * un1) * ((ipi/100) + 1)
code = int(input('Código dos produtos:\n [1] - Peça 1 \n [2] - Peça 2 \n Código: '))
if code == 2:
    vl2 = float(input('Valor da peça 2: '))
    un2 = int(input('Unidades peça 2: '))
    preço2 = (vl2 * un2) * ((ipi/100) + 1)
    print(f'Preço = R${(preço2 + preço1):.2f}')
else:
    print('Código inválido!')
"""
""""
# * Atividade 40
n = int(input('Digite o valor de "n" (1 a 5):'))
if n == 1:
    F = 1 + 1
    print(f'1 + 1/1! = {F:.3f}')
elif n == 2:
    F = 1 + 1 + 1/2
    print(f'1 + 1/1! + 1/2! = {F:.3f}')
elif n == 3:
    F = 1 + 1 + 1/2 + 1/6
    print(f'1 + 1/1! + 1/2! + 1/3! = {F:.3f}')
elif n == 4:
    F = 1 + 1 + 1/2 + 1/6 + 1/24
    print(f'1 + 1/1! + 1/2! + 1/3! + 1/4! = {F:.3f}')
elif n == 5:
    F = 1 + 1 + 1/2 + 1/6 + 1/24 + 1/120
    print(f'1 + 1/1! + 1/2! + 1/3! + 1/4! + 1/5! = {F:.3f}')
else:
    print('Valor inválido')'''


# * Atividade 42
"""x = float(input('Digite o valor de x: '))
if x <= 1:
    print('f(x) = 1')
elif x > 1 and x <= 2:
    print('f(x) = 2')
elif x > 2 and x <= 3:
    print(f'f(x) = {(x ** 2):.3f}')
else:
    print(f'f(x) = {(x ** 3):.3f}')
# * Atividade 43
x = float(input('Digite o valor de x: '))
fx = (5 * x + 3)/((x ** 2 - 16) ** (0.5))
if x > 4:
    print(f'{fx:.3f}')
else:
    print('Indefinição para tal valor')
    
# * Atividade 44
'''mes = int(input('Mês atual: '))
if mes in {1,2,3,4,5,6,7,8,9,10}: # ! Usei dicionário. Tupla e Lista também dá certo, mas pq?
    placa = int(input('Digite os 4 últimos dígitos da placa: '))
    if placa >= 1000 and placa <= 9999:
        ult_dig = placa % 10
        if mes == ult_dig:
            print('O IPVA vence nesse mês')
        else:
            print(f'O IPVA vence no mês {ult_dig} ')
    else:
        print(f'O valor {placa} é inválido')
else:
    print('Mês inválido')'''
#  * Atividade 45
peso = float(input('Digite seu peso: '))
planeta = int(input('Planetas:\n [1] - Mercúrio \n [2] - Vênus \n [3] - Marte \n [4] - Júpiter \n [5] - Saturno \n [6] - Urano \n Escolha: '))
if planeta == 1:
    peso = peso * 0.37
    print(f'Seu peso em Mercúrio seria {peso} Kg')
elif planeta == 2:
    peso = peso * 0.88
    print(f'Seu peso em Vênus seria {peso} Kg ')
elif planeta == 3:
    peso = peso * 0.36
    print(f'Seu peso em Marte seria {peso} Kg')
elif planeta == 4:
    peso = peso * 2.64
    print(f'Seu peso em Júpiter seria de {peso} Kg')
elif planeta == 5:
    peso = peso * 1.15
    print(f'Seu peso em Saturno seria de {peso} Kg')
elif planeta == 6:
    peso = peso * 1.17
    print(f'Seu peso em Urano seria de {peso} Kg')
else:
    print('Planeta Inválido')



# * Atividade 46
n = int(input('Digite um número: '))
if n >= 1000 and n <= 9999:
    dpg = n // 100
    dug = n %  100
    soma = dpg + dug
    soma_quad = soma ** 2
    if soma_quad == n:
        print('O número possui essa propriedade!')
        print(f'{n} = ({dpg} + {dug})^2 = ({soma})^2 = {soma_quad}.')
    else:
        print('O número não possui essa propriedade! ')
        print(f'{n} =! ({dpg} + {dug})^2 = ({soma})^2 = {soma_quad}.')
else:
    print(f'{n} não é um número válido!')


# * Atividade 47

sal = float(input('Salário: '))
inss = sal * (0.08)
lcd = int(input("LCD vendidas: "))
pls = int(input("Plasma vendidas: "))
if lcd >= 10:
    com_lcd = 50 * lcd
elif lcd >=0 and lcd < 10:
    com_lcd = 5 * lcd
if pls >= 20:
    com_pls = 20 * pls
elif pls >= 0 and pls < 20:
    com_pls = 2 * pls
sal_total = (sal + com_lcd + com_pls - inss)
if sal_total >= 500:
    imposto_renda = sal_total * (0.15)
    sal_final = sal_total - imposto_renda
    print(f'Salário fixo = R${sal} \nComissões = R${com_lcd + com_pls} \nDesconto INSS = -R${inss} \nImposto de renda = -R${imposto_renda}')
    print(f'Salário líquido = R${sal_final}')
else:
    print(f'Salário fixo = R${sal} \nComissões = R${com_lcd + com_pls} \nDesconto INSS = R${inss}')
    print(f'Salário líquido = R${sal_total}')

    
# * Atividade 48
entrada = float(input('Preço da entrada: '))
dia_semana = input('Dia da semana: ').capitalize()
musica = input('É dia de música ao vivo?\n(S) - Sim (N) - Não: ').capitalize()
if dia_semana == 'S' or dia_semana == 'T' or dia_semana == 'Q':
    if musica == 'S': # Dia de desconto com Música ao vivo
        entrada_nova = entrada + ( (entrada * 0.15) - (entrada * 0.25) )
        print(f'Entrada = R${entrada_nova}')
    else: # Dia de desconto sem Música ao vivo
        entrada_nova = entrada - (entrada * 0.25)
        print(f'Entrada = R${entrada_nova}')
elif dia_semana == 'A' or dia_semana == 'E' or dia_semana == 'B' or dia_semana == 'D': 
    if musica == 'S': # Dia sem desconto e com música ao vivo
        entrada_nova = entrada + (entrada * 0.15)
        print(f'Entrada = R${entrada_nova}')
    else: # Dia sem desconto e sem música ao vivo
        print(f'Entrada = R${entrada}')
# * Atividade 49

a = float(input('Digite o valor de "a": '))
b = float(input('Digite o valor de "b": '))
c = float(input('Digite o valor de "c": '))
delta = (b ** 2) - (4 * a * c)
if delta >= 0 and a != 0:
    x1 = (- b + delta ** (0.5)) / (2 * a)
    x2 = (- b - delta ** (0.5)) / (2 * a)
    print(f'As raízes são {x1} e {x2}')
else:
    if delta < 0:
        print('O discriminante não está definido para números reais')
    else:
        print('"a" não pode ser zero')

"""
