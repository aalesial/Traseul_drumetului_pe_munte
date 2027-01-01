import random
import math
from evolutie_diferentiala import Problema
from harta import altitudine

class ProblemaAntene(Problema):
    def __init__ (self, harta, nr_antene, inaltime_antena = 10.0, pas_grila = 4, pas_linie = 1.0):
        latime = len(harta[0])
        inaltime = len(harta)

        valori_minime = []
        valori_maxime = []
        for i in range(nr_antene):
            valori_minime.append(0.0) #x
            valori_maxime.append(latime - 1.0)
            valori_minime.append(0.0) #y
            valori_maxime.append(inaltime - 1.0)

        super().__init__(2 * nr_antene, valori_minime, valori_maxime)

        self.harta = harta
        self.nr_antene = nr_antene
        self.inaltime_antena = inaltime_antena #cat de sus e antena fata de sol
        self.pas_linie = pas_linie #pasul cu care mergem pe linia de vedere
        #punctele de pe harta pt care verificam vizibilitatea
        self.puncte_verificate = []
        for y in range(0, inaltime, pas_grila):
            for x in range(0, latime, pas_grila):
                self.puncte_verificate.append((x, y))

    def construieste_antene(self, valori):
        antene = []
        for i in range(self.nr_antene):
            antene.append((valori[2 * i], valori[2 * i + 1]))
        return antene

    def este_vizibil(self, antena, punct):
        ax, ay = antena
        px, py = punct

        ha = altitudine(self.harta, ax, ay) + self.inaltime_antena
        hp = altitudine(self.harta, px, py)

        dx = px - ax
        dy = py - ay
        distanta = math.sqrt(dx * dx + dy * dy)

        #cate puncte verificam pe linia dintre antena si punct
        nr_pasi = int(distanta / self.pas_linie)

        for s in range(1, nr_pasi):
            t = s / nr_pasi
            x = ax + dx * t
            y = ay + dy * t
            inaltime_linie = ha + (hp - ha) * t

            #verificam daca linia de vedere e blocata de un deal
            if altitudine(self.harta, x, y) > inaltime_linie:
                return False

        return True

    def acoperire(self, antene):
        vizibile = 0
        for punct in self.puncte_verificate:
            for antena in antene:
                if self.este_vizibil(antena, punct):
                    vizibile += 1
                    break

        return 100.0 * vizibile / len(self.puncte_verificate)

    def functie_de_adaptare(self, valori):
        antene = self.construieste_antene(valori)
        return self.acoperire(antene)

def amplasare_aleatorie(problema):
    antene = []
    for i in range(problema.nr_antene):
        x = problema.valori_minime[2 * i] + random.random() * (problema.valori_maxime[2 * i] - problema.valori_minime[2 * i])
        y = problema.valori_minime[2 * i + 1] + random.random() * (problema.valori_maxime[2 * i + 1] - problema.valori_minime[2 * i + 1])
        antene.append((x, y))
    return antene

def amplasare_uniforma(problema):
    k = problema.nr_antene
    latime = len(problema.harta[0])
    inaltime = len(problema.harta)

    nr_randuri = int(math.sqrt(k))
    nr_coloane = math.ceil(k / nr_randuri)

    latime_celula = latime / nr_coloane
    inaltime_celula = inaltime / nr_randuri

    antene = []
    for r in range(nr_randuri):
        for c in range(nr_coloane):
            if len(antene) < k:
                x = (c + 0.5) * latime_celula
                y = (r + 0.5) * inaltime_celula
                antene.append((x, y))
    return antene

def deseneaza_acoperirea(problema, valori, ax):
    antene = problema.construieste_antene(valori)
    
    vizibile_x = []
    vizibile_y = []
    moarte_x = []
    moarte_y = []

    for punct in problema.puncte_verificate:
        vizibil = False
        for antena in antene:
            if problema.este_vizibil(antena, punct):
                vizibil = True
                break
        if vizibil:
            vizibile_x.append(punct[0])
            vizibile_y.append(punct[1])
        else:
            moarte_x.append(punct[0])
            moarte_y.append(punct[1])

    ax.scatter(vizibile_x, vizibile_y, s = 8, c = "limegreen", label = "vizibil")
    ax.scatter(moarte_x, moarte_y, s = 8, c = "red", label = "zona moarta")

    antene_x = []
    antene_y = []

    for antena in antene:
        antene_x.append(antena[0])
        antene_y.append(antena[1])

    ax.scatter(antene_x, antene_y, s = 120, c = "black", marker = "^", label = "antena")

    ax.set_title("Acoperire: " + str(round(problema.acoperire(antene), 1)) + "%")
    ax.legend(loc = "upper right")