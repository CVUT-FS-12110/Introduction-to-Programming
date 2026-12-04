# I – Soubory z Pythonu a přesměrování

Čtení a zápis souborů, pracovní adresář skriptu, přesměrování výstupu.

> **Konvence:** `sandbox` je cvičná složka ve vaší domovské složce (Git Bash/WSL: `~/sandbox`, CMD: `%USERPROFILE%\sandbox`). Ve WSL pište místo `python` příkaz `python3`. „N-tý commit od konce“: nejnovější commit je první. ⚑ = rozšiřující úloha nad rámec probrané látky. Každou úlohu ukažte cvičícímu.

### I01.1 · Git Bash · ~2 min

Spusťte `sandbox/ahoj.py` tak, aby se jeho výstup neobjevil na obrazovce, ale uložil do souboru `vystup.txt`. Pak soubor vypište.

*Ukažte:* Příkazy a obsah souboru.

---

### I01.2 ⚑ · CMD · ~2 min

Spusťte `sandbox/ahoj.py` tak, aby se jeho výstup neobjevil na obrazovce, ale uložil do souboru `log.txt`. Pak soubor vypište.

*Ukažte:* Příkazy a obsah souboru.

---

### I02 · libovolný terminál · ~4 min

Skript `sandbox/skripty/cti_soubor.py` čte soubor `vstup.txt`, který leží v `sandbox/data`. Spusťte ho tak, aby fungoval – bez úpravy skriptu a bez přesouvání souborů.

*Ukažte:* Funkční příkaz a vysvětlení, proč ze `sandbox/skripty` nefunguje.

---

### I03.1 · libovolný terminál · ~4 min

Napište skript, který do souboru `pozdrav.txt` zapíše text `Ahoj, svete!`. Spusťte ho a obsah souboru vypište v terminálu.

*Ukažte:* Kód a výpis souboru.

---

### I03.2 · libovolný terminál · ~4 min

Napište skript, který do souboru `data.txt` zapíše text `Python funguje`. Spusťte ho a obsah souboru vypište v terminálu.

*Ukažte:* Kód a výpis souboru.

---

### I03.3 · libovolný terminál · ~4 min

Napište skript, který do souboru `zapis.txt` zapíše text `Dnes je cviceni`. Spusťte ho a obsah souboru vypište v terminálu.

*Ukažte:* Kód a výpis souboru.

---

### I03.4 · libovolný terminál · ~4 min

Napište skript, který do souboru `pozdrav.txt` zapíše text `Hello from VS Code`. Spusťte ho a obsah souboru vypište v terminálu.

*Ukažte:* Kód a výpis souboru.

---

### I03.5 · libovolný terminál · ~4 min

Napište skript, který do souboru `data.txt` zapíše text `Zdravim cviciciho`. Spusťte ho a obsah souboru vypište v terminálu.

*Ukažte:* Kód a výpis souboru.

---

### I04 · libovolný terminál · ~4 min

Z domovské složky spusťte `sandbox/skripty/vytvor_soubor.py`. Najděte, kde vznikl soubor, který skript vytvořil, a vysvětlete proč tam.

*Ukažte:* Cestu k souboru `vystup_skriptu.txt` a vysvětlení.

---

### I05 · libovolný terminál · ~4 min

Napište skript, který sečte čísla v `sandbox/data/cisla.txt` (jedno na řádek) a vypíše výsledek.

*Ukažte:* Kód a výsledek.

---

### I06.1 ⚑ · Git Bash · ~4 min

Spusťte `sandbox/skripty/chyba.py` tak, aby se chybová hláška uložila do souboru `chyba.txt`. Proč nestačí obyčejné `>`?

*Ukažte:* Příkaz, obsah `chyba.txt` a vysvětlení.

---

### I06.2 ⚑ · CMD · ~4 min

Spusťte `sandbox/skripty/chyba.py` tak, aby se chybová hláška uložila do souboru `chyba.txt`. Proč nestačí obyčejné `>`?

*Ukažte:* Příkaz, obsah `chyba.txt` a vysvětlení.

---

### I07.1 ⚑ · Git Bash · ~4 min

Spusťte `sandbox/skripty/vypis_args.py` s argumenty `jablko hruska jahoda` a výstup pošlete rourou do příkazu, který z něj nechá jen řádky obsahující `ja`.

*Ukažte:* Příkaz a výstup.

---

### I07.2 ⚑ · CMD · ~4 min

Spusťte `sandbox/skripty/vypis_args.py` s argumenty `jablko hruska jahoda` a výstup pošlete rourou do příkazu, který z něj nechá jen řádky obsahující `ja`.

*Ukažte:* Příkaz a výstup.

---

### I08 ⚑ · libovolný terminál · ~4 min

Napište skript, který dostane cestu k souboru jako argument příkazové řádky a vypíše největší číslo v souboru. Spusťte ho na `sandbox/data/cisla.txt`.

*Ukažte:* Kód, příkaz a výsledek.

---

### I09.1 · libovolný terminál · ~4 min

Napište skript, který pomocí `pathlib` vypíše absolutní podobu relativní cesty `data.txt`. Spusťte ho ze dvou různých složek a vysvětlete rozdíl.

*Ukažte:* Kód a dva různé výstupy.

---

### I09.2 · libovolný terminál · ~4 min

Napište skript, který pomocí `pathlib` vypíše absolutní podobu relativní cesty `vystup/report.txt`. Spusťte ho ze dvou různých složek a vysvětlete rozdíl.

*Ukažte:* Kód a dva různé výstupy.

---

### I09.3 · libovolný terminál · ~4 min

Napište skript, který pomocí `pathlib` vypíše absolutní podobu relativní cesty `../cisla.txt`. Spusťte ho ze dvou různých složek a vysvětlete rozdíl.

*Ukažte:* Kód a dva různé výstupy.

---

