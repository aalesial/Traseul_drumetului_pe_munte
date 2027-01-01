import math
import matplotlib.pyplot as plt
from evolutie_diferentiala import Parametri, evolutie_diferentiala
from problema_antene import ProblemaAntene, amplasare_aleatorie, amplasare_uniforma


def rulari_multiple(problema, parametri, nr_rulari):
    rezultate = []
    istorice = []
    for r in range(nr_rulari):
        solutie, istoric = evolutie_diferentiala(problema, parametri)
        rezultate.append(solutie.adaptare)
        istorice.append(istoric)

    media = 0.0
    for x in rezultate:
        media += x
    media = media / nr_rulari

    suma = 0.0
    for x in rezultate:
        suma += (x - media) * (x - media)
    abatere = math.sqrt(suma / nr_rulari)

    return media, abatere, istorice


def curba_medie(istorice):
    nr_generatii = len(istorice[0])
    medie = [0.0] * nr_generatii
    for istoric in istorice:
        for g in range(nr_generatii):
            medie[g] += istoric[g]
    for g in range(nr_generatii):
        medie[g] = medie[g] / len(istorice)
    return medie


def grafic_convergenta(ax, titlu):
    ax.set_xlabel("Generatia")
    ax.set_ylabel("Acoperirea medie a celui mai bun individ (%)")
    ax.set_title(titlu)
    ax.legend()


def experiment_f(problema, valori_f, nr_rulari, nr_cromozomi=50, nr_generatii=100):
    print("F       media      abatere")
    fig, ax = plt.subplots()
    for f in valori_f:
        parametri = Parametri(nr_cromozomi=nr_cromozomi, f=f, nr_maxim_generatii=nr_generatii)
        media, abatere, istorice = rulari_multiple(problema, parametri, nr_rulari)
        print(str(f) + "     " + str(round(media, 2)) + "     " + str(round(abatere, 2)))
        ax.plot(curba_medie(istorice), label="F = " + str(f))
    grafic_convergenta(ax, "Influenta lui F (" + str(nr_rulari) + " rulari)")
    return fig


def experiment_cr(problema, valori_cr, nr_rulari, nr_cromozomi=50, nr_generatii=100):
    print("CR      media      abatere")
    fig, ax = plt.subplots()
    for cr in valori_cr:
        parametri = Parametri(nr_cromozomi=nr_cromozomi, cr=cr, nr_maxim_generatii=nr_generatii)
        media, abatere, istorice = rulari_multiple(problema, parametri, nr_rulari)
        print(str(cr) + "     " + str(round(media, 2)) + "     " + str(round(abatere, 2)))
        ax.plot(curba_medie(istorice), label="CR = " + str(cr))
    grafic_convergenta(ax, "Influenta lui CR (" + str(nr_rulari) + " rulari)")
    return fig


def experiment_np(problema, valori_np, nr_rulari, nr_generatii=100):
    print("NP      media      abatere")
    fig, ax = plt.subplots()
    for np_ in valori_np:
        parametri = Parametri(nr_cromozomi=np_, nr_maxim_generatii=nr_generatii)
        media, abatere, istorice = rulari_multiple(problema, parametri, nr_rulari)
        print(str(np_) + "     " + str(round(media, 2)) + "     " + str(round(abatere, 2)))
        ax.plot(curba_medie(istorice), label="NP = " + str(np_))
    grafic_convergenta(ax, "Influenta lui NP (" + str(nr_rulari) + " rulari)")
    return fig


def experiment_comparatie_antene(harta, valori_k, nr_incercari_aleatorii, nr_rulari_de, parametri):
    rezultate_aleator = []
    rezultate_uniform = []
    rezultate_de = []

    print("K     aleator(medie)   uniform   DE(medie)   DE(abatere)")
    for k in valori_k:
        problema = ProblemaAntene(harta, k)

        #amplasare aleatorie
        suma = 0.0
        for i in range(nr_incercari_aleatorii):
            suma += problema.acoperire(amplasare_aleatorie(problema))
        aleator = suma / nr_incercari_aleatorii

        #amplasare uniforma
        uniform = problema.acoperire(amplasare_uniforma(problema))

        #media pe mai multe rulari
        media_de, abatere_de, istorice = rulari_multiple(problema, parametri, nr_rulari_de)

        rezultate_aleator.append(aleator)
        rezultate_uniform.append(uniform)
        rezultate_de.append(media_de)
        print(str(k) + "     " + str(round(aleator, 1)) + "             " + str(round(uniform, 1))
              + "      " + str(round(media_de, 1)) + "        " + str(round(abatere_de, 2)))

    #grafic cu bare
    fig, ax = plt.subplots()
    latime = 0.25
    for i in range(len(valori_k)):
        ax.bar(i - latime, rezultate_aleator[i], latime, color="gray", label="aleator" if i == 0 else None)
        ax.bar(i, rezultate_uniform[i], latime, color="steelblue", label="uniform" if i == 0 else None)
        ax.bar(i + latime, rezultate_de[i], latime, color="seagreen", label="DE" if i == 0 else None)
    etichete = []
    for k in valori_k:
        etichete.append("K = " + str(k))
    ax.set_xticks(range(len(valori_k)))
    ax.set_xticklabels(etichete)
    ax.set_ylabel("Acoperire (%)")
    ax.set_title("Amplasarea antenelor: DE vs. referinte")
    ax.legend()
    return fig


if __name__ == "__main__":
    from harta import genereaza_harta

    harta = genereaza_harta(100, 100, seed=1)
    problema = ProblemaAntene(harta, 4)
    nr_rulari = 5

    experiment_f(problema, [0.4, 0.8, 1.2], nr_rulari).savefig("experiment_f.png")
    experiment_cr(problema, [0.1, 0.5, 0.9], nr_rulari).savefig("experiment_cr.png")
    experiment_np(problema, [10, 30, 50], nr_rulari).savefig("experiment_np.png")
    experiment_comparatie_antene(harta, [2, 4, 6], 20, nr_rulari, Parametri()).savefig("comparatie_antene.png")
    print("Graficele au fost salvate.")
