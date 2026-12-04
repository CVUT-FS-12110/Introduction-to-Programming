# K – Spouštění testů

pytest z terminálu (python -m pytest, -v, -k, jeden soubor), čtení výpisu selhání.

> **Konvence:** `sandbox` je cvičná složka ve vaší domovské složce (Git Bash/WSL: `~/sandbox`, CMD: `%USERPROFILE%\sandbox`). Ve WSL pište místo `python` příkaz `python3`. „N-tý commit od konce“: nejnovější commit je první. ⚑ = rozšiřující úloha nad rámec probrané látky. Každou úlohu ukažte cvičícímu.

### K01 · libovolný terminál · ~2 min

Ve složce `sandbox/testy` spusťte všechny testy pytestem. Kolik testů proběhlo a kolik selhalo?

*Ukažte:* Výstup pytestu.

---

### K02 · libovolný terminál · ~4 min

Ve složce `sandbox/testy` spusťte testy, zjistěte, který selhává, jaká hodnota byla očekávána, jaká vyšla, a najděte chybu v kódu.

*Ukažte:* Výpis selhání a chybný řádek v `calc.py`.

---

### K03.1 · libovolný terminál · ~4 min

Ve složce `sandbox/testy` spusťte pouze testy, které mají v názvu `secti`.

*Ukažte:* Příkaz a výstup jen s vybranými testy.

---

### K03.2 · libovolný terminál · ~4 min

Ve složce `sandbox/testy` spusťte pouze testy, které mají v názvu `prumer`.

*Ukažte:* Příkaz a výstup jen s vybranými testy.

---

### K03.3 · libovolný terminál · ~4 min

Ve složce `sandbox/testy` spusťte pouze testy, které mají v názvu `nasob`.

*Ukažte:* Příkaz a výstup jen s vybranými testy.

---

### K03.4 · libovolný terminál · ~4 min

Ve složce `sandbox/testy` spusťte pouze testy, které mají v názvu `velka`.

*Ukažte:* Příkaz a výstup jen s vybranými testy.

---

### K04 · libovolný terminál · ~4 min

Ve složce `sandbox/testy` opravte chybu v `calc.py` tak, aby prošly všechny testy.

*Ukažte:* Oprava a výstup bez selhání.

---

### K05 · libovolný terminál · ~2 min

Ve složce `sandbox/testy` spusťte testy tak, aby se vypsal název každého testu a jeho výsledek.

*Ukažte:* Výstup s názvy testů.

---

### K06.1 · libovolný terminál · ~4 min

Do `sandbox/testy/test_calc.py` přidejte test funkce `secti` pro vstup -1, 1 a spusťte testy.

*Ukažte:* Nový test a výstup.

---

### K06.2 · libovolný terminál · ~4 min

Do `sandbox/testy/test_calc.py` přidejte test funkce `nasob` pro vstup 0, 5 a spusťte testy.

*Ukažte:* Nový test a výstup.

---

### K06.3 · libovolný terminál · ~4 min

Do `sandbox/testy/test_calc.py` přidejte test funkce `odecti` pro vstup 3, 10 a spusťte testy.

*Ukažte:* Nový test a výstup.

---

### K07.1 · libovolný terminál · ~2 min

Ve složce `sandbox/testy` jsou dva testovací soubory. Spusťte jen testy ze souboru `test_texty.py`.

*Ukažte:* Příkaz a výstup.

---

### K07.2 · libovolný terminál · ~2 min

Ve složce `sandbox/testy` jsou dva testovací soubory. Spusťte jen testy ze souboru `test_calc.py`.

*Ukažte:* Příkaz a výstup.

---

### K08 ⚑ · VS Code · ~4 min

Otevřete `sandbox/testy` ve VS Code, v panelu Testing nastavte pytest a spusťte všechny testy.

*Ukažte:* Panel Testing se zelenými a červeným testem.

---

