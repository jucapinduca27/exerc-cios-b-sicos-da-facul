# Henrique Gomes de Souza e João Vitor de Carvalho
escolha = 0
ultimo_dono = ''
ultimo_animal = ''
ultimo_tipo = ''
ultimo_peso = ''
qtd_atendimentos = 0
qtd_arrecadada = 0
cachorros = 0
gatos = 0
outros = 0
while escolha != 4:
    escolha = int(input(' Opções: \n [1] - Cadastrar atendimento \n [2] - Visualizar atendimentos \n [3] - Estatísticas do dia  \n [4] - Encerrar programa \n Escolha: '))
    if escolha == 1:
        nome_dono = input('Nome do dono: ')
        nome_animal = input(f'Olá, {nome_dono}! Como se chama seu pet?: ')
        tipo_animal = int(input('Tipo do animal: \n [1] - Cachorro \n [2] - Gato \n [3] - Outro \n Escolha: '))
        peso_animal = float(input(f'Adorei o nome {nome_animal}! Quantos Kg o pet tem?:' ))
        if tipo_animal == 1:
            if peso_animal > 0 and peso_animal <= 10:
                    preco = 60
            else: 
                    preco = 80             
        elif tipo_animal == 2:
            if peso_animal > 0 and peso_animal <= 5:
                    preco = 50
            else:
                    preco = 70
        elif tipo_animal == 3:
                    preco = 90
        print(f'O valor da consulta é R${preco}')
        confirmação = 0
        while confirmação != 'S' or confirmação != 'N':
               confirmação = input('Deseja confirmar o cadastro?: ').upper()
               if confirmação == 'S':
                      ultimo_dono = nome_dono
                      ultimo_animal = nome_animal
                      ultimo_peso = peso_animal
                      qtd_arrecadada += preco
                      qtd_atendimentos += 1
                      if tipo_animal == 1:
                             ultimo_animal = 'Cachorro'
                             cachorros += 1
                      elif tipo_animal == 2:
                             ultimo_animal = 'Gato'
                             gatos += 1
                      elif tipo_animal == 3:
                             ultimo_animal = 'Outro'
                             outros += 1
                      print('Cadastro realizado')
                      break
               elif confirmação == 'N':
                      print('Cadastro cancelado')
    elif escolha == 2:
           print('Visualização do último atendimento')
           print(f'Nome do último dono: {ultimo_dono}')
           print(f'Nome do último pet: {nome_animal}')
           print(f'Tipo do último animal: {ultimo_animal}')
           print(f'Peso do último animal: {ultimo_peso}Kg ')
    elif escolha == 3:
           print('Estatísticas do dia: ')
           print(f'Quantidade de atendimentos: {qtd_atendimentos}')
           print(f'Quantidade arreacadada: R${qtd_arrecadada}')
           print(f'Quantidade de cachorros atendidos: {cachorros}')
           print(f'Quantidade de gatos atendidos: {gatos} ')
           print(f'Quantidade de animais do tipo "Outro" atendidos: {outros}')
else:
       print('Programa encerrado!')
             
           
    

                      
   
                

