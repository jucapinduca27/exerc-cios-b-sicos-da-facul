
# TODO: 13
# * Atividade 1
'''x = int(input('Digite: '))
if x >= 0:
    if x % 2 == 0:
        print(f'{x} é PAR')
    else:
        print(f'{x} é ÍMPAR')
else:
    print(f'{x} é NEGATIVO')'''
# * Atividade 2
'''x = float(input('Digite o primeiro número: '))
y = float(input('Digite o segundo número: '))
if x == y:
    print('Iguais')
else:
    print('Diferentes')'''
# * Atividade 3
'''x = int(input('Digite: '))
y = int(input('Digite: '))
s = x + y
if s > 10:
    print(f'{s} é maior que 10')
else:
    print('A soma não é maior que 10')'''
# * Atividade 4  
'''x =  int(input('Digite: ')) # ! E para os casos >=25 < 40, >40 3 <=80 ?
if x > 80:
    print(f'{x} é maior que 80')
if x == 40:
    print(f'{x} se chama quarenta')
if x < 25:
    print(f'{x} é menor que 25')'''
# * Atividade 5
'''x = int(input('Digite o número: '))
if x % 2 == 0 :
    print(f'{x} é divisível por 2')
    if x % 5 == 0:
        print(f'{x} é divisível por 5 também')
        if x % 10 == 0:
            print(f'{x} ainda é divisível por 10 também')
else:
    print(f'{x} não é divisível nenhum deles')'''
# * Atividade 6 
'''x = float(input('Digite um número:'))
if x > (-10) and x <= 30:
    print(f'{x:.2f} pertence ao intervalo (-10, 30]')
else:
    print(f'{x:.2f} não pertence ao intervalo (-10, 30]')'''
# * Atividade 7
'''x = int(input('Digite um número:'))  # ! Tem um jeito melhor pra fzr isso?
if x >= 1 and x <= 12:
    if x == 1:
        print(f'{x} corresponde ao mês Janeiro')
    if x == 2:
        print(f'{x} corresponde ao mêsFevereiro')
    if x == 3:
        print(f'{x} corresponde ao mês Março')
    if x == 4:
        print(f'{x} corresponde ao mês Abril')
    if x == 5:
        print(f'{x} corresponde ao mês Maio')
    if x == 6:
        print(f'{x} corresponde ao mês Junho')
    if x == 7:
        print(f'{x} corresponde ao mês Julho')
    if x == 8:
        print(f'{x} corresponde ao mês Agosto')
    if x == 9:
        print(f'{x} corresponde ao mês Setembro')
    if x == 10:
        print(f'{x} corresponde ao mês Outubro')
    if x == 11:
        print(f'{x} corresponde ao mês Novembro')
    if x == 12:
        print(f'{x} corresponde ao mêsDezembro')
else:
    print(f'{x} Não corresponde a nenhum mês')'''
# * Atividade 8
'''x = float(input('Digite o primeiro valor: '))  # ! Tem um jeito melhor pra fzr isso?
y = float(input('Digite o segundo  valor: '))
z = float(input('Digite o terceiro valor: '))
if x > y and x > z:
    print(f'{x} é o maior')
if y > x and y > z:
    print(f'{y} é o maior')
if z > x and z > y:
    print(f'{z} é o maior')
else:
    print('Algo está errado')'''

# * Atividade 9  
'''x = float(input('Digite o primeiro número: ')) # ! Tem um jeito melhor pra fzr isso?
y = float(input('Digite o segundo  número: '))
z = float(input('Digite o terceiro número: '))
if x > y and x > z:
    if y > z:
        print(f'{z}, {y}, {x}')
    if z > y: 
        print(f'{y}, {z}, {x}')

if y > x and y > z:
    if x > z:
        print(f'{z}, {x}, {y}')
    if z > x:
        print(f'{x}, {z}, {y}')

if z > x and z > y:
    if x > y:
        print(f'{y}, {x}, {z}')
    if y > x:
        print(f'{x}, {y}, {z}')
else:
    ('Algo tá errado? Algum dos números são iguais')'''
# * Atividade 10 
'''x = float(input('Digite o primeiro número: '))
y = float(input('Digite o segundo  número: '))
xqd =  x ** 2
yqd =  y ** 2
if xqd < yqd:
    print(f'({x})^2 = {xqd:.3f} é menor que ({y})^2 = {yqd:.3f}')
else:
    print(f'({y})^2 = {yqd:.3f} é menor que ({x})^2 = {xqd:.3f}')'''
# * Atividade 11 
'''v = float(input('Digite um número: '))
w = float(input('Digite um número: '))
x = float(input('Digite um número: '))
y = float(input('Digite um número: '))
z = float(input('Digite um número: '))
contador = 0
if v < 0:
    contador += 1
if w < 0:
    contador += 1
if x < 0:
    contador += 1
if y < 0:
    contador += 1
if z < 0: 
    contador += 1
print(f'Há {contador} números negativos dentre os 5') '''
# * Atividade 12
'''sal = float(input('Digite o salário: ')) # ! Não entendi direito
prest = float(input('Valor das prestações: '))
if sal > 0 and prest > 0:
    if prest <= sal * 0.3:
        print('Empréstimo aprovado!')
    else:
        print('Empréstimo reprovado!')
else:
    print('Valores inválidos!')'''
# * Atividade 14:
'''idade = int(input('Digite sua idade: '))
if idade >= 0 and idade <= 18:
    print(f'Com {idade} anos, é uma pessoa menor de idade')
if idade > 18 and idade <= 64:
    print(f'Com {idade} anos, é uma pessoa maior de idade')
else:
    if idade > 0 and idade > 65:
        print(f'Com {idade} anos, é uma pessoa idosa')
    else:
        print('Idade inválida')'''
# * Atividade 15:
'''mes = int(input('Digite o número correspondente ao mês: '))
if mes in range(1, 13):
    if mes == 1 or mes == 3 or mes == 5 or mes == 7 or mes == 8 or mes == 10 or mes == 12:
        print('Esse mês tem 31 dias')
    elif mes == 2:
        print('Esse mês tem 28 dias')
    else:
        print('Esse mês tem 30 dias')
else:
    print('Mês inválido!')'''
        
# * Atividade 16:
'''a = float(input('Digite o 1° valor: '))
b = float(input('Digite o 2° valor: '))
c = float(input('Digite o 3° valor: '))
if a > b and a > c:
    mdp = ((a*5) + 2.5 * (b + c))/10
    print(f'A média ponderada é: {mdp}')
if b > a and b > c:
    mdp = ((b*5) + 2.5 * (a + c))/10
    print(f'A média ponderada é: {mdp}')
if c > a and c > b:
    mdp = ((c*5) + 2.5 * (b + a))/10
    print(f'A média ponderada é: {mdp}')'''
# * Atividade 17
'''
sal  = float(input('Digite o seu salário atual: ')) 
code = int(input("""Cargos e respectivos códigos:\n
[101] - Gerente
[102] - Analista
[103] - Programador
[104] - Designer\n
Digite o código referente ao cargo: """))
if code in {101,102,103,104}:
    if code == 101:
            print(f'Seu cargo é o de Gerente. Portanto, seu salário continua sendo R${sal}.')
    if code == 102:
            novo_sal = sal + (sal*(0.005))
            print(f'Seu cargo é de Analista. Então, seu salário que era de R${sal} passa a ser R${novo_sal}, uma diferença de R${novo_sal-sal}.')
    if code == 103:
            novo_sal = sal + (sal*(0.015))
            print(f'Seu cargo é de Programador. Então, seu salário que era de R${sal} passa a ser R${novo_sal}, uma diferença de R${novo_sal - sal}')
    if code == 104:
            novo_sal = sal + (sal*(0.03))
            print(f'Seu cargo é de Designer. Então, seu salário que era de R${sal} passa a ser R${novo_sal}, uma diferença de R${novo_sal - sal}.')
else:
    novo_sal = sal + (sal * 0.4)
    print(f'Seu cargo é desconhecido. Assim, seu salário que era de R${sal} passa a ser R${novo_sal}, uma diferença de {novo_sal - sal}')'''
# * Atividade 18
'''n1 = float(input('Digite sua nota: '))
n2 = float(input('Digite sua nota: '))
n3 = float(input('Digite sua nota: '))
escolha = input('Deseja média simples "a" ou ponderada "p": ').capitalize()
if escolha == 'A':
    print(f'Sua média é {((n1+n2+n3)/3):.2f}')
elif escolha == 'P':
    media_ponderada = ((n1 * 3) + (n2 * 3) + (n3 * 4))/10
    print(f'Sua média é {media_ponderada:.2f}')
else:
    print('Escolha inválida')'''
# * Atividade 19
'''
import math
a = int(input('Digite o tamanho do primeiro lado: '))
b = int(input('Digite o tamanho do segundo  lado: '))
c = int(input('Digite o tamanho do terceiro lado: '))
if a + b > c and a + c > b and b + c > a: # Desigualdade Triangular
    s = (a + b + c)/2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c)) # Fórmula de Herom
    print(f'Triângulo é possível e a área é {area:.3f} u.a')
else:
    print('Triângulo é impossível')
'''
# * Atividade 20
'''a = int(input('Digite o tamanho do primeiro lado: '))
b = int(input('Digite o tamanho do segundo  lado: '))
c = int(input('Digite o tamanho do terceiro lado: '))
if a + b > c and b + c > a and c + a > b: # Desigualdade triangular
    print('Os lados formam um triângulo:')
    if a == b == c:
        print('Equilátero')
    elif a == b or a == c or b == c: # ! Por que só funciona sendo 'elif' e não 'if' ?
        print('Isósceles')
    else:
        print('Escaleno')
else:
    print('Os lados não formam um triângulo')
'''
# * Atividade 21
'''a = int(input('Digite o primeiro número: '))
b = int(input('Digite o segundo  número: '))
if a % b == 0 and b % a:
    print('São múltiplos')
else:
    print('Não são múltiplos')
'''
# * Atividade 22
'''n1 = float(input('Digite a primeira nota: ')) 
n2 = float(input('Digite a segunda  nota: '))
n3 = float(input('Digite a terceira nota: '))
média = (n1 + n2 + n3) / 3
if média >= 6:
    print(f'Aprovado, sua média é {média:.1f}')
else:
    print(f'Reprovado, sua média é {média:.1f}')'''

# * Atividade 23
'''n1 = float(input('Digite a primeira nota: ')) 
n2 = float(input('Digite a segunda  nota: '))
n3 = float(input('Digite a terceira nota: '))
média = (n1 + n2 + n3) / 3
if média >= 7:
    print(f'Aprovado, sua média é {média}')
if média >= 5 and média < 7:
    print(f'Recuperação, sua média é {média}')
else:
    print(f'Reprovado, sua média é {média}')
# //elif média >= 0 and média < 5:
    #//print(f'Reprovado, sua média é {média}')'''
# * Atividade 24
'''compra = float(input('Digite o valor da compra: '))
if compra > 0 and compra <= 500: 
    prest = compra / 5
    print(f'Você comprou R${compra}, equivalente a 5x de R${prest:.2f} sem juros! ')
elif compra > 500:  # ! Por que só funciona sendo 'elif' e não 'if' ?
    prest = compra / 8
    print(f'Você comprou R${compra}, equivalente a 8x de R${prest:.2f} sem juros!')
else:
    print('Valor inválido')'''
# * Atividade 25
'''w = int(input('Largura da imagem: ')) # ! Assumindo que canto inferior esquerdo fica em (0,0)
h = int(input('Altura  da imagem: ')) 
x, y = map(int, input('Posição (x,y) do ponto: ').split())
if w > x >= 0 and h > y >= 0:
    print(f'O ponto ({x}, {y}) pertence à imagem {w}x{h}')
else:
    print(f'O ponto ({x}, {y}) não pertence à imagem {w}x{h}')'''
# * Atividade 13