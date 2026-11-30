from turtle import *
from random import randint
import math

# ===============================
class Etoile:
    def __init__(self):
        self.reset()

    def reset(self):
        # Angle aléatoire
        self.angle = randint(0, 360)
        # Distance initiale depuis le centre
        self.dist = randint(1, 5)
        # Vitesse d'éloignement
        self.vitesse = randint(10, 25)
        # Longueur de la traînée
        self.longueur = randint(20, 50)

    def dessiner(self):
        rad = math.radians(self.angle)
        # Coordonnées de départ (centre)
        x0 = self.dist * math.cos(rad)
        y0 = self.dist * math.sin(rad)
        # Coordonnées de fin (ligne plus loin selon longueur)
        x1 = (self.dist + self.longueur) * math.cos(rad)
        y1 = (self.dist + self.longueur) * math.sin(rad)

        # Couleur selon distance
        if self.dist < 200:
            color("red")
        else:
            color("blue")

        pensize(max(1, self.vitesse // 5))
        goto(x0, y0)
        down()
        goto(x1, y1)
        up()

    def deplacer(self):
        self.dist += self.vitesse
        # Quand elle sort du tunnel, on reset
        if self.dist > 400:
            self.reset()
            
            

    
screen = Screen()
screen.addshape("SQL.GIF")


perso = Turtle()
perso.shape("SQL.GIF")
perso.color("white")
perso.penup()
perso.goto(-0, -300)




# ===============================
def animer():
    ht()
    up()
    tracer(0, 0)
    bgcolor("black")
    
    

    # Créer les étoiles
    etoiles = [Etoile() for _ in range(150)]

    while True:
        clear()
        for e in etoiles:
            e.deplacer()
            e.dessiner()
        update()

    done()

animer()
