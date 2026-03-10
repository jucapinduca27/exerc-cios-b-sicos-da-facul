# * Atividade Avaliativa 2
# * Luiz Louriano & João Carvalho
# todo: Casos com entradas iguais
a = int(input("Digite um número: "))
b = int(input("Digite um número: "))
c = int(input("Digite um número: "))
if a > b : 
    if b > c:
        print(f"  {a} > {b} >  {c}")
    else: # c >= b
        if (a > c):
           print(f" {a} >  {c} >  {b}")
        else: # c > a
           print(f"  {c} > {a} >  {b}")
else: # b >= a
    if a > c:
        print(f"{b} > {a} > {c}")
    else: # c >= a
        if c > b:
            print(f"{c} > {b} > {a}")
        else: # b > c
            print(f"{b} > {c} > {a}")



            