import random
import math


def genereaza_harta(latime, inaltime, nr_munti=20, seed=None):
    if seed is not None:
        random.seed(seed)

    harta = []
    for y in range(inaltime):
        harta.append([0.0] * latime)

    for m in range(nr_munti):
        cx = random.uniform(0, latime) #centrul muntelui
        cy = random.uniform(0, inaltime)
        h = random.uniform(30, 100) #inaltimea maxima
        r = random.uniform(0.04, 0.10) * latime #cat de lat e muntele

        for y in range(inaltime):
            for x in range(latime):
                d2 = (x - cx) * (x - cx) + (y - cy) * (y - cy)
                harta[y][x] += h * math.exp(-d2 / (2 * r * r))

    return harta


def altitudine(harta, x, y):
    xi = int(round(x))
    yi = int(round(y))

    if xi < 0:
        xi = 0
    if yi < 0:
        yi = 0
    if xi > len(harta[0]) - 1:
        xi = len(harta[0]) - 1
    if yi > len(harta) - 1:
        yi = len(harta) - 1

    return harta[yi][xi]


def deseneaza_harta(harta, ax):
    ax.imshow(harta, cmap="terrain", origin="lower")
    ax.contour(harta, colors="black", linewidths=0.3, levels=10)
