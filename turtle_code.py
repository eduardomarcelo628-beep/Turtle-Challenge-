import turtle
import colorsys

print("Olá! Bem-vindo ao desafio de programação com a biblioteca Turtle!")
print("Digite '1' para desenhar o SunStar!")
print("Digite '2' para desenhar o Galaxy Mandala!")
print("Digite '3' para desenhar o Rainbow Star!")

selecao_usuario = input("Escolha uma opção (1, 2 ou 3): ")

def desenhar_sunstar():
    t_sunstar = turtle.Turtle()
    s_sunstar = turtle.Screen()
    s_sunstar.bgcolor("black")

    t_sunstar.speed(0)
    turtle.tracer(3, 0)

    h_sunstar = 0.04
    n_sunstar = 300

    for i in range(500):
        c_sunstar = colorsys.hsv_to_rgb(h_sunstar, 0.95, 1)
        h_sunstar += 0.12 / n_sunstar
        if h_sunstar > 0.16:
            h_sunstar = 0.04
        
        t_sunstar.color(c_sunstar)
        t_sunstar.width(1)

        t_sunstar.forward(i * 1.3)
        t_sunstar.left(154)
        t_sunstar.forward(i * 0.2)
        t_sunstar.left(2)


def desenhar_galaxymandala():
    galaxymandala_screen = turtle.Screen()
    galaxymandala_screen.bgcolor("black")

    t_galaxymandala = turtle.Turtle()
    t_galaxymandala.speed(0)
    t_galaxymandala.width(2)
    t_galaxymandala.hideturtle()

    h_galaxymandala = 0

    for i in range(720):

        color=colorsys.hsv_to_rgb(h_galaxymandala, 1, 1)
        t_galaxymandala.pencolor(color)

        t_galaxymandala.forward(i * 0.4)
        t_galaxymandala.left(59)
        t_galaxymandala.circle(90, 60)

        h_galaxymandala += 0.003


def desenhar_rainbowstar():
    rainbowstar_screen = turtle.Screen()
    rainbowstar_screen.bgcolor("black")

    t_rainbowstar = turtle.Turtle()
    t_rainbowstar.speed(0)
    t_rainbowstar.width(2)
    t_rainbowstar.hideturtle()

    h_rainbowstar = 0

    for i in range(500):

        c_rainbowstar = colorsys.hsv_to_rgb(h_rainbowstar, 1, 1)
        t_rainbowstar.pencolor(c_rainbowstar)

        t_rainbowstar.forward(i)
        t_rainbowstar.left(144)

        h_rainbowstar += 0.005

if selecao_usuario == "1":
    desenhar_sunstar()

elif selecao_usuario == "2":
    desenhar_galaxymandala()

elif selecao_usuario == "3":
    desenhar_rainbowstar()

else:
    print("Opção inválida. Por favor, escolha 1, 2 ou 3.")


turtle.done()
