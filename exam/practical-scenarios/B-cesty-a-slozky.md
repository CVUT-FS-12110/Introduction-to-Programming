# B – Cesty a složky

Pracovní adresář, relativní a absolutní cesta, přechody mezi složkami, výpis obsahu.

> **Konvence:** `sandbox` je cvičná složka ve vaší domovské složce (Git Bash/WSL: `~/sandbox`, CMD: `%USERPROFILE%\sandbox`). Ve WSL pište místo `python` příkaz `python3`. „N-tý commit od konce“: nejnovější commit je první. ⚑ = rozšiřující úloha nad rámec probrané látky. Každou úlohu ukažte cvičícímu.

### B01 ⚑ · CMD · ~2 min

Otevřete CMD a zjistěte, ve které složce se nacházíte. Jakou roli má tato složka?

*Ukažte:* Cestu a vysvětlení.

---

### B02 · Git Bash · ~2 min

Otevřete Git Bash a zjistěte, ve které složce jste. Proč cesta začíná `/c/`?

*Ukažte:* Výstup a vysvětlení.

---

### B03.1 ⚑ · CMD · ~2 min

Přejděte do složky `sandbox/skripty` a vypište její obsah.

*Ukažte:* Výpis obsahu.

---

### B03.2 · Git Bash · ~2 min

Přejděte do složky `sandbox/data` a vypište její obsah.

*Ukažte:* Výpis obsahu.

---

### B03.3 ⚑ · CMD · ~2 min

Přejděte do složky `sandbox/projekty` a vypište její obsah.

*Ukažte:* Výpis obsahu.

---

### B03.4 · Git Bash · ~2 min

Přejděte do složky `sandbox/testy` a vypište její obsah.

*Ukažte:* Výpis obsahu.

---

### B04.1 · Git Bash · ~4 min

Vypište obsah složky `sandbox/data` včetně skrytých souborů, aniž byste do ní přešli.

*Ukažte:* Výpis, ve kterém je vidět skrytý soubor.

---

### B04.2 ⚑ · CMD · ~4 min

Vypište obsah složky `sandbox/data` včetně skrytých souborů, aniž byste do ní přešli.

*Ukažte:* Výpis, ve kterém je vidět skrytý soubor.

---

### B05.1 · Git Bash · ~2 min

Přejděte do `sandbox/projekty/kalkulacka`. Odtud se jediným příkazem `cd` dostaňte do `sandbox/data`.

*Ukažte:* Příkaz `cd` s relativní cestou a `pwd`.

---

### B05.2 · Git Bash · ~2 min

Přejděte do `sandbox/projekty/kalkulacka`. Odtud se jediným příkazem `cd` dostaňte do `sandbox/skripty`.

*Ukažte:* Příkaz `cd` s relativní cestou a `pwd`.

---

### B05.3 · Git Bash · ~2 min

Přejděte do `sandbox/projekty/kalkulacka`. Odtud se jediným příkazem `cd` dostaňte do `sandbox/testy`.

*Ukažte:* Příkaz `cd` s relativní cestou a `pwd`.

---

### B05.4 · Git Bash · ~2 min

Přejděte do `sandbox/projekty/kalkulacka`. Odtud se jediným příkazem `cd` dostaňte do `sandbox/data/zaloha`.

*Ukažte:* Příkaz `cd` s relativní cestou a `pwd`.

---

### B06.1 · Git Bash · ~2 min

V `sandbox` vytvořte jediným příkazem vnořené složky `rok1/zima/ukoly` a ověřte, že vznikly.

*Ukažte:* Příkaz a výpis.

---

### B06.2 ⚑ · CMD · ~2 min

V `sandbox` vytvořte jediným příkazem vnořené složky `projekt/src/data` a ověřte, že vznikly.

*Ukažte:* Příkaz a výpis.

---

### B06.3 · Git Bash · ~2 min

V `sandbox` vytvořte jediným příkazem vnořené složky `a/b/c` a ověřte, že vznikly.

*Ukažte:* Příkaz a výpis.

---

### B07 · Git Bash · ~2 min

Zjistěte celou (absolutní) cestu k souboru `ahoj.py` v sandboxu a ověřte ji tím, že s ní soubor spustíte z kořenové složky `/`.

*Ukažte:* Absolutní cestu a spuštění s ní.

---

### B08.1 · Git Bash · ~4 min

Přejděte do `sandbox/projekty/hra`. Odtud vypište obsah souboru `sandbox/data/cisla.txt` pomocí relativní cesty.

*Ukažte:* Příkaz s relativní cestou a obsah souboru.

---

### B08.2 ⚑ · CMD · ~4 min

Přejděte do `sandbox/projekty/hra`. Odtud vypište obsah souboru `sandbox/data/vstup.txt` pomocí relativní cesty.

*Ukažte:* Příkaz s relativní cestou a obsah souboru.

---

### B09.1 · Git Bash · ~2 min

Přejděte do `sandbox/data/zaloha` a pak se jediným příkazem vraťte do své domovské složky.

*Ukažte:* Příkazy a výpis aktuální složky.

---

### B09.2 ⚑ · CMD · ~2 min

Přejděte do `sandbox/data/zaloha` a pak se jediným příkazem vraťte do své domovské složky.

*Ukažte:* Příkazy a výpis aktuální složky.

---

### B10 · Git Bash · ~2 min

Zjistěte, kolik souborů s příponou `.py` je ve složce `sandbox/skripty` a kolik souborů je tam celkem.

*Ukažte:* Příkazy a obě čísla.

---

### B11.1 ⚑ · CMD · ~2 min

Zkopírujte soubor `sandbox/data/cisla.txt` do složky `sandbox/data/zaloha` a ověřte výpisem.

*Ukažte:* Příkaz a výpis cílové složky.

---

### B11.2 · Git Bash · ~2 min

Zkopírujte soubor `sandbox/data/jmena.csv` do složky `sandbox/data/zaloha` a ověřte výpisem.

*Ukažte:* Příkaz a výpis cílové složky.

---

### B11.3 ⚑ · CMD · ~2 min

Zkopírujte soubor `sandbox/data/vstup.txt` do složky `sandbox/data/zaloha` a ověřte výpisem.

*Ukažte:* Příkaz a výpis cílové složky.

---

### B12.1 · Git Bash · ~2 min

V `sandbox` vytvořte prázdný soubor `pokus.txt`, přejmenujte ho na `hotovo.txt` a přesuňte do `sandbox/data`.

*Ukažte:* Příkazy a výpis `sandbox/data`.

---

### B12.2 ⚑ · CMD · ~2 min

V `sandbox` vytvořte prázdný soubor `navrh.txt`, přejmenujte ho na `final.txt` a přesuňte do `sandbox/data`.

*Ukažte:* Příkazy a výpis `sandbox/data`.

---

### B13.1 ⚑ · Git Bash · ~4 min

Někde v `sandbox` je soubor `tajemstvi.txt`. Najděte ho příkazem v terminálu (ne Průzkumníkem).

*Ukažte:* Příkaz a nalezenou cestu.

---

### B13.2 ⚑ · CMD · ~4 min

Někde v `sandbox` je soubor `cisla_stara.txt`. Najděte ho příkazem v terminálu (ne Průzkumníkem).

*Ukažte:* Příkaz a nalezenou cestu.

---

### B13.3 ⚑ · Git Bash · ~4 min

Někde v `sandbox` je soubor `bez_pripony`. Najděte ho příkazem v terminálu (ne Průzkumníkem).

*Ukažte:* Příkaz a nalezenou cestu.

---

### B14.1 · Git Bash · ~2 min

V `sandbox` vytvořte složku `smazat_me` s jedním souborem uvnitř a pak celou složku smažte příkazem.

*Ukažte:* Příkazy a výpis, že složka zmizela.

---

### B14.2 ⚑ · CMD · ~2 min

V `sandbox` vytvořte složku `docasna` s jedním souborem uvnitř a pak celou složku smažte příkazem.

*Ukažte:* Příkazy a výpis, že složka zmizela.

---

### B15 · Git Bash · ~4 min

Ze složky `sandbox/data` postupně proveďte `cd .`, `cd ..` a `cd /` a po každém kroku vypište, kde jste. Vysvětlete rozdíl.

*Ukažte:* Tři výpisy `pwd` a vysvětlení.

---

### B16.1 ⚑ · CMD · ~2 min

V CMD jste ve své domovské složce. Jediným příkazem přejděte do `C:\Windows`.

*Ukažte:* Příkaz a výpis aktuální složky.

---

### B16.2 ⚑ · CMD · ~2 min

V CMD jste ve své domovské složce. Jediným příkazem přejděte do `D:\`.

*Ukažte:* Příkaz a výpis aktuální složky.

---

### B16.3 ⚑ · CMD · ~2 min

V CMD jste ve své domovské složce. Jediným příkazem přejděte do `C:\Program Files`.

*Ukažte:* Příkaz a výpis aktuální složky.

---

### B17.1 · Git Bash · ~2 min

Zkopírujte celou složku `sandbox/data/zaloha` včetně obsahu jako `sandbox/zaloha2` a ověřte výpisem.

*Ukažte:* Příkaz a `ls -R` nové složky.

---

### B17.2 · Git Bash · ~2 min

Zkopírujte celou složku `sandbox/data/zaloha` včetně obsahu jako `sandbox/kopie_zalohy` a ověřte výpisem.

*Ukažte:* Příkaz a `ls -R` nové složky.

---

### B17.3 · Git Bash · ~2 min

Zkopírujte celou složku `sandbox/data/zaloha` včetně obsahu jako `sandbox/archiv` a ověřte výpisem.

*Ukažte:* Příkaz a `ls -R` nové složky.

---

### B18.1 · Git Bash · ~2 min

Přejděte do `sandbox/data`, pak do `sandbox/projekty/hra` a jedním krátkým příkazem se vraťte do předchozí složky.

*Ukažte:* Příkazy a `pwd`.

---

### B18.2 · Git Bash · ~2 min

Přejděte do `sandbox/skripty`, pak do `sandbox/data/zaloha` a jedním krátkým příkazem se vraťte do předchozí složky.

*Ukažte:* Příkazy a `pwd`.

---

### B18.3 · Git Bash · ~2 min

Přejděte do `sandbox/testy`, pak do `sandbox/skripty` a jedním krátkým příkazem se vraťte do předchozí složky.

*Ukažte:* Příkazy a `pwd`.

---

### B19 · Git Bash · ~4 min

Vypište obsah proměnné `HOME` a `PATH`. Najděte v `PATH` složku, ze které se spouští `python`.

*Ukažte:* Výstupy a nalezenou složku.

---

### B20.1 · Git Bash · ~2 min

Pomocí nápovědy v terminálu (ne internetu) zjistěte, co dělá přepínač `-S` příkazu `ls`, a vyzkoušejte ho.

*Ukažte:* Řádek nápovědy a ukázku použití.

---

### B20.2 · Git Bash · ~2 min

Pomocí nápovědy v terminálu (ne internetu) zjistěte, co dělá přepínač `-t` příkazu `ls`, a vyzkoušejte ho.

*Ukažte:* Řádek nápovědy a ukázku použití.

---

### B20.3 · Git Bash · ~2 min

Pomocí nápovědy v terminálu (ne internetu) zjistěte, co dělá přepínač `-r` příkazu `ls`, a vyzkoušejte ho.

*Ukažte:* Řádek nápovědy a ukázku použití.

---

### B20.4 · Git Bash · ~2 min

Pomocí nápovědy v terminálu (ne internetu) zjistěte, co dělá přepínač `-w` příkazu `wc`, a vyzkoušejte ho.

*Ukažte:* Řádek nápovědy a ukázku použití.

---

### B20.5 · Git Bash · ~2 min

Pomocí nápovědy v terminálu (ne internetu) zjistěte, co dělá přepínač `-n` příkazu `head`, a vyzkoušejte ho.

*Ukažte:* Řádek nápovědy a ukázku použití.

---

### B21.1 · Git Bash · ~2 min

Otevřete `sandbox/data/vstup.txt` v editoru `nano`, změňte heslo na `zelena-zebra`, uložte a ověřte výpisem.

*Ukažte:* Uložený soubor (`cat`).

---

### B21.2 · Git Bash · ~2 min

Otevřete `sandbox/data/vstup.txt` v editoru `nano`, změňte heslo na `modry-slon`, uložte a ověřte výpisem.

*Ukažte:* Uložený soubor (`cat`).

---

### B21.3 · Git Bash · ~2 min

Otevřete `sandbox/data/vstup.txt` v editoru `nano`, změňte heslo na `rychla-zelva`, uložte a ověřte výpisem.

*Ukažte:* Uložený soubor (`cat`).

---

