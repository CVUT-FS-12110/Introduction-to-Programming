# L – VS Code

Interpreter, debugger, vyhledávání, Source Control, kódování souboru.

> **Konvence:** `sandbox` je cvičná složka ve vaší domovské složce (Git Bash/WSL: `~/sandbox`, CMD: `%USERPROFILE%\sandbox`). Ve WSL pište místo `python` příkaz `python3`. „N-tý commit od konce“: nejnovější commit je první. ⚑ = rozšiřující úloha nad rámec probrané látky. Každou úlohu ukažte cvičícímu.

### L01.1 ⚑ · VS Code · ~2 min

Vytvořte ve složce `sandbox/vscode-venv` venv a nastavte ve VS Code tento venv jako interpreter. Ukažte, kde to je vidět.

*Ukažte:* Stavový řádek / Python: Select Interpreter.

---

### L01.2 ⚑ · VS Code · ~2 min

Vytvořte ve složce `sandbox/projekt-a` venv a nastavte ve VS Code tento venv jako interpreter. Ukažte, kde to je vidět.

*Ukažte:* Stavový řádek / Python: Select Interpreter.

---

### L02.1 ⚑ · VS Code · ~4 min

Ve VS Code nastavte breakpoint na řádek 3 v `sandbox/skripty/ladeni.py` a v debuggeru zjistěte, jakou hodnotu má `soucet`, když se program poprvé zastaví s `i == 3`.

*Ukažte:* Panel Variables s hodnotou.

---

### L02.2 ⚑ · VS Code · ~4 min

Ve VS Code nastavte breakpoint na řádek 3 v `sandbox/skripty/ladeni.py` a v debuggeru zjistěte, jakou hodnotu má `soucet`, když se program poprvé zastaví s `i == 4`.

*Ukažte:* Panel Variables s hodnotou.

---

### L02.3 ⚑ · VS Code · ~4 min

Ve VS Code nastavte breakpoint na řádek 3 v `sandbox/skripty/ladeni.py` a v debuggeru zjistěte, jakou hodnotu má `soucet`, když se program poprvé zastaví s `i == 5`.

*Ukažte:* Panel Variables s hodnotou.

---

### L03.1 ⚑ · VS Code · ~2 min

Otevřete `sandbox` ve VS Code a vyhledejte všechny soubory, které obsahují text `import sys`.

*Ukažte:* Panel Search s výsledky.

---

### L03.2 ⚑ · VS Code · ~2 min

Otevřete `sandbox` ve VS Code a vyhledejte všechny soubory, které obsahují text `def secti`.

*Ukažte:* Panel Search s výsledky.

---

### L03.3 ⚑ · VS Code · ~2 min

Otevřete `sandbox` ve VS Code a vyhledejte všechny soubory, které obsahují text `input(`.

*Ukažte:* Panel Search s výsledky.

---

### L04 ⚑ · VS Code · ~2 min

Otevřete `sandbox/projekty/kalkulacka` ve VS Code a v panelu Source Control ukažte, které soubory jsou změněné. Zobrazte rozdíl u `calc.py`.

*Ukažte:* Panel Source Control a diff.

---

### L05 ⚑ · VS Code · ~4 min

V `sandbox/projekty/hra` změňte `hra.py` a commitněte změnu jen přes panel Source Control (bez terminálu). Pak ověřte `git log` v terminálu.

*Ukažte:* Commit v `git log`.

---

### L06.1 ⚑ · VS Code · ~2 min

S otevřenou složkou `sandbox` otevřete soubor `ladeni.py` jen pomocí klávesnice, bez procházení Exploreru.

*Ukažte:* Otevřený soubor.

---

### L06.2 ⚑ · VS Code · ~2 min

S otevřenou složkou `sandbox` otevřete soubor `test_calc.py` jen pomocí klávesnice, bez procházení Exploreru.

*Ukažte:* Otevřený soubor.

---

### L06.3 ⚑ · VS Code · ~2 min

S otevřenou složkou `sandbox` otevřete soubor `jmena.csv` jen pomocí klávesnice, bez procházení Exploreru.

*Ukažte:* Otevřený soubor.

---

### L06.4 ⚑ · VS Code · ~2 min

S otevřenou složkou `sandbox` otevřete soubor `tajemstvi.txt` jen pomocí klávesnice, bez procházení Exploreru.

*Ukažte:* Otevřený soubor.

---

### L07 ⚑ · VS Code · ~4 min

Soubor `sandbox/data/stary_export.csv` se ve VS Code zobrazuje s rozbitou diakritikou. Zjistěte, v jakém kódování je uložen, otevřete ho správně a zjistěte, jaké konce řádků používá.

*Ukažte:* Správně zobrazené `město;počet obyvatel` a údaje ve stavovém řádku.

---

### L08 ⚑ · VS Code · ~2 min

Ve VS Code otevřete `sandbox/skripty/ladeni.py`, označte jen první tři řádky a spusťte pouze je.

*Ukažte:* Výsledek v Python terminálu / REPL.

---

### L09.1 ⚑ · VS Code · ~2 min

V `sandbox/skripty/ladeni.py` přejmenujte proměnnou `soucet` na `celkem` všude najednou funkcí editoru (ne ručně) a ověřte, že skript stále funguje.

*Ukažte:* Upravený kód a běh.

---

### L09.2 ⚑ · VS Code · ~2 min

V `sandbox/skripty/ladeni.py` přejmenujte proměnnou `soucet` na `suma` všude najednou funkcí editoru (ne ručně) a ověřte, že skript stále funguje.

*Ukažte:* Upravený kód a běh.

---

### L09.3 ⚑ · VS Code · ~2 min

V `sandbox/skripty/ladeni.py` přejmenujte proměnnou `soucet` na `vysledek` všude najednou funkcí editoru (ne ručně) a ověřte, že skript stále funguje.

*Ukažte:* Upravený kód a běh.

---

### L10.1 · Git Bash · ~2 min

Z terminálu otevřete složku `sandbox/projekty/hra` ve VS Code jedním příkazem.

*Ukažte:* Otevřené okno VS Code se správnou složkou.

---

### L10.2 · Git Bash · ~2 min

Z terminálu otevřete složku `sandbox/projekty/kalkulacka` ve VS Code jedním příkazem.

*Ukažte:* Otevřené okno VS Code se správnou složkou.

---

### L10.3 · Git Bash · ~2 min

Z terminálu otevřete složku `sandbox/projekty/pozdrav` ve VS Code jedním příkazem.

*Ukažte:* Otevřené okno VS Code se správnou složkou.

---

