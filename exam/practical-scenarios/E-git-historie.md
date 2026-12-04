# E – Git historie

log, show, HEAD~N, autoři, tagy, blame, hledání v historii.

> **Konvence:** `sandbox` je cvičná složka ve vaší domovské složce (Git Bash/WSL: `~/sandbox`, CMD: `%USERPROFILE%\sandbox`). Ve WSL pište místo `python` příkaz `python3`. „N-tý commit od konce“: nejnovější commit je první. ⚑ = rozšiřující úloha nad rámec probrané látky. Každou úlohu ukažte cvičícímu.

### E01 · Git Bash · ~2 min

Zjistěte, kolik commitů má větev `master` v repozitáři `sandbox/projekty/kalkulacka`.

*Ukažte:* Příkaz a číslo.

---

### E02.1 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kdo je autorem druhého commitu od konce (nejnovější commit je první).

*Ukažte:* Jméno autora a příkaz, kterým ho zjistil.

---

### E02.2 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kdo je autorem třetího commitu od konce (nejnovější commit je první).

*Ukažte:* Jméno autora a příkaz, kterým ho zjistil.

---

### E02.3 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kdo je autorem čtvrtého commitu od konce (nejnovější commit je první).

*Ukažte:* Jméno autora a příkaz, kterým ho zjistil.

---

### E02.4 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kdo je autorem pátého commitu od konce (nejnovější commit je první).

*Ukažte:* Jméno autora a příkaz, kterým ho zjistil.

---

### E03 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kdo a kdy poprvé přidal soubor `README.md`.

*Ukažte:* Příkaz a commit.

---

### E04.1 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kdo naposledy upravil řádek s `def secti` v souboru `calc.py`.

*Ukažte:* Příkaz a jméno.

---

### E04.2 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kdo naposledy upravil řádek s `def odecti` v souboru `calc.py`.

*Ukažte:* Příkaz a jméno.

---

### E04.3 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kdo naposledy upravil řádek s `def nasob` v souboru `calc.py`.

*Ukažte:* Příkaz a jméno.

---

### E04.4 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kdo naposledy upravil řádek s `if b == 0` v souboru `calc.py`.

*Ukažte:* Příkaz a jméno.

---

### E05.1 ⚑ · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kolik commitů vytvořil(a) Jana Nováková.

*Ukažte:* Příkaz a číslo.

---

### E05.2 ⚑ · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kolik commitů vytvořil(a) Tomáš Černý.

*Ukažte:* Příkaz a číslo.

---

### E05.3 ⚑ · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kolik commitů vytvořil(a) Petr Svoboda.

*Ukažte:* Příkaz a číslo.

---

### E05.4 ⚑ · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, kolik commitů vytvořil(a) Lucie Dvořáková.

*Ukažte:* Příkaz a číslo.

---

### E06.1 · Git Bash · ~2 min

Zjistěte datum a čas posledního commitu v repozitáři `sandbox/projekty/kalkulacka`.

*Ukažte:* Příkaz a datum.

---

### E06.2 · Git Bash · ~2 min

Zjistěte datum a čas posledního commitu v repozitáři `sandbox/projekty/hra`.

*Ukažte:* Příkaz a datum.

---

### E07.1 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zobrazte, co přesně se změnilo v commitu se zprávou „Oprava deleni nulou“.

*Ukažte:* Výstup `git show` a slovní popis změny.

---

### E07.2 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zobrazte, co přesně se změnilo v commitu se zprávou „Pridano nasobeni“.

*Ukažte:* Výstup `git show` a slovní popis změny.

---

### E07.3 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zobrazte, co přesně se změnilo v commitu se zprávou „Upraven README“.

*Ukažte:* Výstup `git show` a slovní popis změny.

---

### E08.1 · Git Bash · ~2 min

Zjistěte zkrácený hash posledního commitu v repozitáři `sandbox/projekty/kalkulacka`.

*Ukažte:* Příkaz a hash.

---

### E08.2 · Git Bash · ~2 min

Zjistěte zkrácený hash posledního commitu v repozitáři `sandbox/projekty/hra`.

*Ukažte:* Příkaz a hash.

---

### E08.3 · Git Bash · ~2 min

Zjistěte zkrácený hash posledního commitu v repozitáři `sandbox/projekty/spolecny`.

*Ukažte:* Příkaz a hash.

---

### E09.1 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` najděte commit, jehož zpráva obsahuje slovo „deleni“.

*Ukažte:* Příkaz a nalezený commit.

---

### E09.2 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` najděte commit, jehož zpráva obsahuje slovo „odcitani“.

*Ukažte:* Příkaz a nalezený commit.

---

### E09.3 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` najděte commit, jehož zpráva obsahuje slovo „testy“.

*Ukažte:* Příkaz a nalezený commit.

---

### E10.1 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` vypište, jak vypadal soubor `calc.py` v čtvrtém commitu od konce (nejnovější commit je první) – bez přepnutí repozitáře do jiného stavu.

*Ukažte:* Příkaz a obsah souboru.

---

### E10.2 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` vypište, jak vypadal soubor `calc.py` v šestém commitu od konce (nejnovější commit je první) – bez přepnutí repozitáře do jiného stavu.

*Ukažte:* Příkaz a obsah souboru.

---

### E11 · Git Bash · ~2 min

Zjistěte, jaké tagy má repozitář `sandbox/projekty/kalkulacka` a ke kterému commitu patří.

*Ukažte:* Příkaz a commit.

---

### E12 ⚑ · Git Bash · ~4 min

Kolik commitů na větvi `master` v `sandbox/projekty/kalkulacka` vzniklo po tagu `v1.0`?

*Ukažte:* Příkaz a číslo.

---

### E13.1 · Git Bash · ~2 min

Zobrazte historii repozitáře `sandbox/projekty/kalkulacka` jako graf včetně všech větví, jeden commit na řádek.

*Ukažte:* Výstup s grafem.

---

### E13.2 · Git Bash · ~2 min

Zobrazte historii repozitáře `sandbox/projekty/hra` jako graf včetně všech větví, jeden commit na řádek.

*Ukažte:* Výstup s grafem.

---

### E14 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` pomocí reflogu zjistěte, ze které větve se naposledy přepínalo na `master`.

*Ukažte:* Příkaz a odpovídající řádek reflogu.

---

