import matplotlib.pyplot as plt

from evolutie_diferentiala import Parametri, evolutie_diferentiala
from harta import genereaza_harta, deseneaza_harta

#from problema_traseu import ProblemaTraseu, deseneaza_traseu
from problema_antene import ProblemaAntene, deseneaza_acoperirea

def citeste_numar(mesaj, implicit):
    text = input(mesaj + " [" + str(implicit) + "]: ")
    if text.strip() == "":
        return implicit
    return type(implicit)(text)


def grafic_convergenta(istoric, ax):
    ax.plot(istoric)
    ax.set_xlabel("Generatia")
    ax.set_ylabel("Cea mai buna adaptare")
    ax.set_title("Convergenta")


def main():
    harta = genereaza_harta(100, 100, seed=1)

    print("1 - Traseul optim")
    print("2 - Amplasarea antenelor")
    optiune = citeste_numar("Alege problema", 1)

    np_ = citeste_numar("NP (nr. cromozomi)", 50)
    cr = citeste_numar("CR", 0.9)
    f = citeste_numar("F", 0.8)
    generatii = citeste_numar("Nr. generatii", 100)
    parametri = Parametri(nr_cromozomi=np_, cr=cr, f=f, nr_maxim_generatii=generatii)

    if optiune == 1:
        n = citeste_numar("N (puncte intermediare)", 8)
        w = citeste_numar("w (ponderea distantei)", 0.5)
        #problema = ProblemaTraseu(harta, (5.0, 5.0), (90.0, 90.0), n, w)
    else:
        k = citeste_numar("K (nr. antene)", 4)
        problema = ProblemaAntene(harta, k)

    solutie, istoric = evolutie_diferentiala(problema, parametri)
    print("Cea mai buna adaptare:", solutie.adaptare)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    deseneaza_harta(harta, ax1)
    if optiune == 1:
        #deseneaza_traseu(problema, solutie.valori, ax1)
        pass
    else:
        deseneaza_acoperirea(problema, solutie.valori, ax1)
    grafic_convergenta(istoric, ax2)
    plt.show()


if __name__ == "__main__":
    main()
