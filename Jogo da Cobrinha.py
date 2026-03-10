import turtle 
import time
import random

delay = 0.1

# Pontuação
pontos = 0
pontos_max = 0

# Configurando tela
wn = turtle.Screen()
wn.title("Jogo da Cobrinha")
wn.bgcolor("Black")
wn.setup(width=600,height=600)
wn.tracer(0) # Desliga atualizações na tela

# Cabeça da cobrinha
cabeça = turtle.Turtle()
cabeça.speed(0)
cabeça.shape("circle")
cabeça.color("Green")
cabeça.penup() # Rastro. Nesse caso, a cobra não deixa rastros
cabeça.goto(0, 0)
cabeça.setheading == "stop"

# Comida da cobrinha
comida = turtle.Turtle()
comida.speed(0)
comida.shape("circle")
comida.color("Red")
comida.penup() 
comida.goto(0, 100)
comida.setheading == "stop"

segmentos = []

# Caneta?
caneta = turtle.Turtle()
caneta.speed(0)
caneta.shape("square") # Não Importa, pois não é possível ver
caneta.color("White")
caneta.penup()
caneta.hideturtle()
caneta.goto(0, 260)
caneta.write("Pontos: 0  Pontos máx: 0", align="center", font=("Bold", 24, "normal"))

def go_up():
    if cabeça.setheading != "Down": # Consertar, morrer ao ir de cima pra baixo
        cabeça.setheading = "Up"
def go_down():
    if cabeça.setheading != "Up": # Consertar, morrer ao ir de baixo pra cima
        cabeça.setheading = "Down"
def go_left():
    if cabeça.setheading != "Right": # Consertar, morrer ao ir de esquerda pra direita
        cabeça.setheading = "Left"
def go_right():
    if cabeça.setheading != "Left": # Consertar, morrer ao ir de direita pra esquerda
         cabeça.setheading = 'Right'
def move():
    if cabeça.setheading == "Up":
        y = cabeça.ycor()
        cabeça.sety(y + 20)
    if cabeça.setheading == "Down":
        y = cabeça.ycor()
        cabeça.sety(y - 20)
    if cabeça.setheading == "Left":
        x = cabeça.xcor()
        cabeça.setx(x - 20)
    if cabeça.setheading == "Right":
        x = cabeça.xcor()
        cabeça.setx(x + 20)

# Teclado
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")

# Loop principal do jogo
while True:
    wn.update()
    # Checar colisão com a borda
    if cabeça.xcor() > 290 or cabeça.xcor() < -290 or cabeça.ycor() > 290 or cabeça.ycor() < -290:
        time.sleep(1)
        cabeça.goto(0, 0)
        cabeça.setheading = "stop"
        # Esconder segmentos
        for segmento in segmentos:
            segmento.goto(1000, 1000)
        # Limpar segmentos das listas
        segmentos.clear()
        # Resetar pontuação
        pontos = 0
        # Restar delay
        delay = 0.1

        caneta.clear()
        caneta.write("Pontos: {}  Pontos máx: {}".format(pontos, pontos_max), align="center", font=("Bold", 24, "normal"))
    # Checar colisão com a comida
    if cabeça.distance(comida) < 20:
        # Mudar comida para lugar aleatório na tela
        x = random.randint(-290, 290)
        y = random.randint(-290, 290)
        comida.goto(x, y)
        # Adicionar segmento
        novo_segmento = turtle.Turtle()
        novo_segmento.speed(0)
        novo_segmento.shape("circle")
        novo_segmento.color("Green")
        novo_segmento.penup()
        segmentos.append(novo_segmento)
        # Aumentar velocidade quando comer
        delay -= 0.005
        # Pontuação
        pontos += 10
        if pontos > pontos_max:
            pontos_max = pontos
        caneta.clear()
        caneta.write("Pontos: {}  Pontos máx: {}".format(pontos, pontos_max), align="center", font=("Bold", 24, "normal"))
    # Mover último segmento primeiro
    for indice in range(len(segmentos)-1, 0, -1):
        x = segmentos[indice - 1].xcor()
        y = segmentos[indice - 1].ycor()
        segmentos[indice].goto(x, y)
    # Mover segmento 0 para onde a cabeça está
    if len(segmentos) > 0:
        x = cabeça.xcor()
        y = cabeça.ycor()
        segmentos[0].goto(x, y)
    
    move()
    # Checar colisões com segmentos
    for segmento in segmentos:
        if segmento.distance(cabeça) < 20:
            time.sleep(1)
            cabeça.goto(0, 0)
            cabeça.setheading = "stop"
            # Esconder segmentos
            for segmento in segmentos:
                segmento.goto(1000, 1000)
            # Limpar segmentos da lista
            segmentos.clear()
            # Zerar pontuação, Retornar delay
            pontos = 0
            delay = 0.1
            caneta.clear()
            caneta.write("Pontos: {}  Pontos máx: {}".format(pontos, pontos_max), align="center", font=("Bold", 24, "normal"))


    time.sleep(delay)




wn.mainloop()
