import random

class Cromozom:
    def __init__(self, nr_gene, valori_minime, valori_maxime):
        self.valori = [0.0] * nr_gene
        self.adaptare = 0.0
        # initializare uniforma in limitele fiecarei gene
        for i in range(nr_gene):
            self.valori[i] = valori_minime[i] + random.random() * (valori_maxime[i] - valori_minime[i])

    def copie(self):
        c = Cromozom.__new__(Cromozom)
        c.valori = list(self.valori)
        c.adaptare = self.adaptare
        return c


class Problema:

    def __init__(self, nr_gene, valori_minime, valori_maxime):
        self.nr_gene = nr_gene
        self.valori_minime = valori_minime
        self.valori_maxime = valori_maxime

    def functie_de_adaptare(self, valori):
        raise NotImplementedError


class Parametri:
    def __init__(self, nr_cromozomi=50, cr=0.9, f=0.8, nr_maxim_generatii=100):
        self.nr_cromozomi = nr_cromozomi #NP
        self.cr = cr #rata de incrucisare
        self.f = f #factorul de amplificare
        self.nr_maxim_generatii = nr_maxim_generatii #criteriul de terminare


def initializare(problema, parametri):
    populatie = []
    for i in range(parametri.nr_cromozomi):
        populatie.append(Cromozom(problema.nr_gene, problema.valori_minime, problema.valori_maxime))
    return populatie


def calcul_adaptare(populatie, problema):
    for c in populatie:
        c.adaptare = problema.functie_de_adaptare(c.valori)


def cel_mai_adaptat(populatie):
    best = populatie[0]
    for c in populatie:
        if c.adaptare > best.adaptare:
            best = c
    return best


def evolutie_diferentiala(problema, parametri):
    populatie = initializare(problema, parametri)
    calcul_adaptare(populatie, problema)
    istoric = []

    for generatie in range(parametri.nr_maxim_generatii):
        populatie_noua = []

        for individ_existent in populatie:
            indivizi = [individ_existent]
            while len(indivizi) < 4:
                candidat = populatie[random.randrange(len(populatie))]
                if candidat not in indivizi:
                    indivizi.append(candidat)

            #mutatie + incrucisare binomiala
            individ_potential = individ_existent.copie()
            punct_divizare = random.randrange(problema.nr_gene)
            for gena in range(problema.nr_gene):
                if gena == punct_divizare or random.random() < parametri.cr:
                    individ_potential.valori[gena] = indivizi[3].valori[gena] + parametri.f * (
                        indivizi[1].valori[gena] - indivizi[2].valori[gena])
                else:
                    individ_potential.valori[gena] = indivizi[0].valori[gena]

                #readucerea genei in limite
                if individ_potential.valori[gena] < problema.valori_minime[gena]:
                    individ_potential.valori[gena] = problema.valori_minime[gena]
                if individ_potential.valori[gena] > problema.valori_maxime[gena]:
                    individ_potential.valori[gena] = problema.valori_maxime[gena]

            #selectie
            individ_potential.adaptare = problema.functie_de_adaptare(individ_potential.valori)
            if individ_potential.adaptare >= individ_existent.adaptare:
                populatie_noua.append(individ_potential)
            else:
                populatie_noua.append(individ_existent)

        populatie = populatie_noua
        istoric.append(cel_mai_adaptat(populatie).adaptare)

    return cel_mai_adaptat(populatie), istoric