
# TODO: 10
# * Atividade 1
'''
n1 = int(input('Digite:'))
n2 = int(input('Digite:'))
print(f'Multiplicando {n1}x{n2} = {n1*n2}')'''

# * Atividade 2,3
'''
n = int(input('Digite um número qualquer:'))
print(f'Antecessor é {n-1} e sucessor é {n+1}')'''

# * Atividade 4,5
'''
n1 = int(input('Digite o primeiro número:'))
n2 = int(input('Digite o segundo número:'))
n3 = int(input('Digite o terceiro número:'))
md = (n1+n2+n3)/3
print(f'A média entre ({n1}, {n2}, {n3}) é: {md:.2f}')'''

# * Atividade 6
'''
n1 = float(input('1° nota:'))
n2 = float(input('2° nota:'))
mdp = (n1*3 + n2*7)/10
print(f'A média ponderada é: {mdp}')'''

# * Atividade 7 
''' # ! map aplica um propriedade a uma lista, criada pelo split.()
x1, y1 = map(float, input('Digite as coordenadas x e y do ponto 1: ').split())
x2, y2 = map(float, input('Digite as coordenadas x e y do ponto 2: ').split()) 
manh_dist = abs(x1 - x2) + abs(y1 - y2)
euclidean_dis = ((x2-x1)**2 + (y2-y1)**2)**(1/2)
print(f'A distância Manhattan é {manh_dist}')
print(f'A distância Euclideana é {euclidean_dis:.2f}')'''

# * Atividade 8
'''
n1 = float(input('1° número:'))
n2 = float(input('2° número:'))
n3 = float(input('3° número:'))
md = (n1+n2+n3)/3
print(f'A média entre ({n1},{n2},{n3}) é: {md:.2f}')'''

# * Atividade 9
'''
hrs, mns = map(int, input('Digite as horas e os minutos: ').split())
tempo_decorrido =  hrs * 60 + mns 
print(f'Tempo decorrido: {tempo_decorrido} minutos')
'''
# ! Atividade 10
'''
hr1, mn1 = map(int, input('Digite o primeiro horário no formato HH:MM: ').split(':'))
hr2, mn2 = map(int, input('Digite o segundo  horário no formato HH:MM: ').split(':'))
'''


# * Atividade 11
'''
conta = float(input('Quanto que deu a conta do restaurante?: '))
taxa = conta * 0.1
total = conta + taxa
print(f'Adicionando a taxa R${taxa:.2f}, o total fica R${total:.2f}')
print(f'Para cada pessoa, a conta fica R${total/2}')'''

# * Atividade 12
'''
qt1 = int(input('Insira a quantia desejada: ')) 
ncq = qt1 // 50 # 1 resto 35
qt2 = qt1 % 50 # 35
nvi = qt2 // 20 # 1 resto 15
qt3 = qt2 % 20 # 15
ndz = qt3 // 10 # 1 resto 5
total = (ncq * 50) + (nvi * 20) + (ndz * 10)
resto = qt1 - total
print(f""' Notas de R$ 50: {ncq}
           Notas de R$ 20: {nvi}
           Notas de R$ 10: {ndz}
           Total entregue: R$ {total}
           Resto R$ {resto}""")'''


    