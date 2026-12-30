# Planificator montan cu evoluție diferențială

Proiect la disciplina Inteligență artificială, tema 5: Algoritmul de evoluție diferențială.

Echipa: Lefter Alesia, Chira Ioana

## Rezumatul temei

Aplicația folosește algoritmul de evoluție diferențială, în varianta standard (DE/rand/1/bin), pentru a rezolva două probleme distincte de optimizare cu reprezentare reală. Ambele probleme se desfășoară pe același teren montan, descris de o hartă de altitudini.

1. Traseul optim al unui drumeț. Se caută coordonatele (x, y) a N puncte intermediare între o cabană și un vârf. Costul combină două criterii printr-o pondere w: cost = w * distanță + (1 - w) * dificultate. Distanța și dificultatea (pantele) se calculează parcurgând traseul pe harta de altitudini și sunt normalizate față de linia dreaptă înainte de ponderare. Deoarece algoritmul din curs maximizează funcția de adaptare, aceasta este -cost. Variind ponderea w, analizăm cum se schimbă traseul: de la unul scurt, dar abrupt, la unul mai lung, dar ușor de parcurs.
2. Amplasarea antenelor (posturi Salvamont). Se caută coordonatele (x, y) a K antene. Fitness-ul este procentul din suprafața hărții vizibil din cel puțin o antenă, calculat prin verificarea liniei de vedere peste relief. Obiectivul este maximizarea acoperirii. Rezultatul DE este comparat cu o amplasare aleatorie și cu o amplasare uniformă (grilă), folosind același număr de antene.

În ambele cazuri, funcția de fitness nu are o expresie analitică simplă: se calculează prin parcurgerea hărții. Cele două probleme folosesc același nucleu DE. Pentru fiecare problemă se fac mai multe rulări și se analizează influența parametrilor F, CR și NP asupra calității soluției și asupra vitezei de convergență.

## Rulare

```
pip install -r requirements.txt
python main.py
```

## Structura

- evolutie_diferentiala.py - nucleul DE (comun)
- harta.py - generarea și citirea hărții de altitudini
- problema_traseu.py - problema 1
- problema_antene.py - problema 2
- experimente.py - rulări multiple, influența parametrilor, comparații
- main.py - pornirea aplicației și interfața
- test_de.py - test rapid al nucleului DE

## Împărțirea sarcinilor

### Lefter Alesia

Proiectare
- Structura generală a aplicației și interfața dintre nucleul DE și probleme: funcția de fitness și limitele variabilelor.
- Modelarea problemei 1: reprezentarea traseului, calculul distanței și al dificultății, combinarea lor cu ponderea w.

Implementare
- Nucleul DE: inițializarea populației, mutația (v = a + F * (b - c)) și tratarea valorilor care ies din limite.
- Încărcarea și generarea hărții de altitudini.
- Problema 1: eșantionarea segmentelor traseului, calculul distanței și al dificultății, fitness-ul ponderat.
- Vizualizarea problemei 1: traseul desenat pe hartă, animația evoluției și profilul de altitudine.

Testare și experimente
- Problema 1: traseele obținute pentru mai multe valori ale lui w, afișate pe aceeași hartă. Pentru fiecare traseu se raportează lungimea și panta maximă sau medie.
- Problema 1: comparația cu linia dreaptă.
- Mai multe rulări pentru problema 1: media și abaterea standard a fitness-ului.
- Influența parametrului F asupra rezultatelor și a vitezei de convergență, pentru ambele probleme.

Documentație
- Descrierea problemei 1 și modul de rezolvare.
- Aspectele teoretice despre DE: reprezentare, mutație.
- Codul relevant, rezultatele și comentariile pentru problema 1 și pentru experimentele cu F.

### Chira Ioana

Proiectare
- Interfața grafică: fereastra principală, alegerea problemei, setarea parametrilor.
- Modelarea problemei 2: reprezentarea antenelor și calculul acoperirii.

Implementare
- Nucleul DE: încrucișarea binomială cu probabilitatea CR, selecția și bucla de generații.
- Interfața grafică: setarea parametrilor F, CR, NP, numărul de generații, N, K și ponderea w.
- Problema 2: verificarea liniei de vedere și calculul procentului de acoperire.
- Amplasările de referință pentru comparație: aleatorie și uniformă.
- Vizualizarea problemei 2: harta de acoperire, cu zonele vizibile și cele moarte, plus pozițiile antenelor.
- Graficul de convergență: cel mai bun fitness pe generații, comun pentru ambele probleme.

Testare și experimente
- Problema 2: comparația dintre DE, amplasarea aleatorie (media pe mai multe încercări) și amplasarea uniformă, pentru mai multe valori ale lui K.
- Mai multe rulări pentru problema 2: media și abaterea standard a acoperirii.
- Influența parametrilor CR și NP asupra rezultatelor și a vitezei de convergență, pentru ambele probleme.

Documentație
- Descrierea problemei 2 și modul de rezolvare.
- Aspectele teoretice despre DE: încrucișare, selecție, parametri.
- Codul relevant, rezultatele și comentariile pentru problema 2 și pentru experimentele cu CR și NP.

### Sarcini comune
- Integrarea celor două probleme în aplicație și testarea finală.
- Tabelele și graficele finale ale experimentelor.
- Concluziile și bibliografia.
- Pregătirea prezentării.
