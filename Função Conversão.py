def conversion(segs): 
    mins = segs // 60 
    segs_resto = segs % 60 
    hrs = mins // 60 
    min_resto = mins % 60
    print(f'{segs} ssegundos equivalem à {hrs} horas, {min_resto} minutos e {segs_resto} segundos')

def main():
    segs = float(input('Digite a quantidade de segundos: '))
    conversion(segs)

main()

def conversion(segs): 
    mins = segs // 60 
    segs_resto = segs % 60 
    hrs = mins // 60 
    min_resto = mins % 60
    return hrs, min_resto, segs_resto

def main():
    segs = float(input('Digite a quantidade de segundos: '))
    hrs, min_resto, segs_resto = conversion(segs)
    print(f'{segs} s equivale à {hrs} hrs, {min_resto} min e {segs_resto} s')

main()