import math

class Forme:
    def __init__(self, longueur):
        self.longueur = longueur
    def aire(self):
        pass
    def perimetre(self):
        pass

class Cercle(Forme):
    def aire(self):
        aire = 3.14*(self.longueur/2)**2
        return aire
    def perimetre(self):
        perimetre = 2*3.14*(self.longueur/2)
        return perimetre

class Triangle(Forme):
    def aire(self):
        aire = (math.sqrt(3) / 4)*self.longueur**2
        return aire
    def perimetre(self):
        perimetre = 3*self.longueur
        return perimetre

class Rectangle(Forme):
    def aire(self):
        aire = self.longueur**2
        return aire
    def perimetre(self):
        perimetre = 4*self.longueur
        return perimetre

class Pentagone(Forme):
    def aire(self):
        aire = (5*(self.longueur**2)) / (4 * math.tan(3.14/5))
        return aire
    def perimetre(self):
        perimetre = 5*self.longueur
        return perimetre

class Hexagone(Forme):
    def aire(self):
        aire = (3*math.sqrt(3) / 2)*(self.longueur**2)
        return aire
    def perimetre(self):
        perimetre = 6*self.longueur
        return perimetre

class Heptagone(Forme):
    def aire(self):
        aire = (7*(self.longueur**2)) / (4 * math.tan(3.14/7))
        return aire
    def perimetre(self):
        perimetre = 7*self.longueur
        return perimetre

class Octagone(Forme):
    def aire(self):
        aire = 2*(1 + math.sqrt(2))*self.longueur**2
        return aire
    def perimetre(self):
        perimetre = 8*self.longueur
        return perimetre
#Holy #$%# that was a lot of writing / ctrl c + v

list_Forme = [Cercle(6), Triangle(7), Rectangle(15), Pentagone(9), Hexagone(4), Heptagone(17), Octagone(8)]

for forme in list_Forme:
    print(f"{forme.__class__.__name__}: "
          f"Aire = {round(forme.aire(), 2)} "
          f"Perimetre = {round(forme.perimetre(), 2)} ")
#Wahoo 