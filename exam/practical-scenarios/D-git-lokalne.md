# D – Git lokálně

init, status, diff, add, commit, restore, .gitignore, identita.

> **Konvence:** `sandbox` je cvičná složka ve vaší domovské složce (Git Bash/WSL: `~/sandbox`, CMD: `%USERPROFILE%\sandbox`). Ve WSL pište místo `python` příkaz `python3`. „N-tý commit od konce“: nejnovější commit je první. ⚑ = rozšiřující úloha nad rámec probrané látky. Každou úlohu ukažte cvičícímu.

### D01 · Git Bash · ~2 min

Otevřete Git Bash v repozitáři `sandbox/projekty/kalkulacka` a zjistěte, zda a co je v něm změněno oproti poslednímu commitu.

*Ukažte:* Výstup `git status` a slovní shrnutí.

---

### D02.1 · Git Bash · ~2 min

Zjistěte, zda složka `sandbox/projekty/prazdny` je git repozitář.

*Ukažte:* Příkaz a odpověď.

---

### D02.2 · Git Bash · ~2 min

Zjistěte, zda složka `sandbox/projekty/hra` je git repozitář.

*Ukažte:* Příkaz a odpověď.

---

### D03.1 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte složku `cviceni`, udělejte z ní git repozitář, vytvořte v ní soubor `ahoj.py` a commitněte ho se zprávou „Prvni commit“.

*Ukažte:* `git log` s vaším commitem.

---

### D03.2 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte složku `pokus`, udělejte z ní git repozitář, vytvořte v ní soubor `main.py` a commitněte ho se zprávou „Pridan soubor“.

*Ukažte:* `git log` s vaším commitem.

---

### D03.3 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte složku `moje_prace`, udělejte z ní git repozitář, vytvořte v ní soubor `prvni.py` a commitněte ho se zprávou „Zakladni struktura“.

*Ukažte:* `git log` s vaším commitem.

---

### D03.4 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte složku `ukol_01`, udělejte z ní git repozitář, vytvořte v ní soubor `skript.py` a commitněte ho se zprávou „Start projektu“.

*Ukažte:* `git log` s vaším commitem.

---

### D03.5 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte složku `projekt_x`, udělejte z ní git repozitář, vytvořte v ní soubor `program.py` a commitněte ho se zprávou „Init projektu“.

*Ukažte:* `git log` s vaším commitem.

---

### D03.6 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte složku `zkouska`, udělejte z ní git repozitář, vytvořte v ní soubor `ahoj.py` a commitněte ho se zprávou „Prvni commit“.

*Ukažte:* `git log` s vaším commitem.

---

### D04 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` ukažte, které řádky souboru `calc.py` se změnily oproti poslednímu commitu.

*Ukažte:* Výstup `git diff` a co přibylo.

---

### D05 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zahoďte necommitnutou změnu v `calc.py` (vraťte ho do stavu posledního commitu). Soubor `poznamky.txt` nechte být.

*Ukažte:* `git status` po úpravě.

---

### D06 ⚑ · Git Bash · ~2 min

Zjistěte, jaké jméno a e-mail použije git pro vaše commity na tomto počítači.

*Ukažte:* Příkazy a výstup (nebo zjištění, že nic nastaveno není).

---

### D07 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/spolecny` změňte soubor `README.md` a přidejte ho do stage. Ukažte, co vypíše `git diff` a co `git diff --staged`, a vysvětlete rozdíl.

*Ukažte:* Oba výstupy a vysvětlení.

---

### D08 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` přidejte `calc.py` do stage a pak ho ze stage zase odeberte, aniž byste přišli o změnu v souboru.

*Ukažte:* `git status` po každém kroku.

---

### D09 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` je soubor `hra.log`, ale `git status` ho nehlásí. Zjistěte proč.

*Ukažte:* Soubor, který za to může, a jeho obsah.

---

### D10 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zařiďte, aby git ignoroval soubor `poznamky.txt`. Ověřte v `git status`.

*Ukažte:* `.gitignore` a `git status`.

---

### D11 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` commitněte pouze soubor `poznamky.txt` (změna v `calc.py` má zůstat necommitnutá).

*Ukažte:* `git log -1 --stat` a `git status`.

---

### D12.1 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte repozitář s jedním commitem se zprávou „Prvni commit“ a pak zprávu tohoto commitu změňte na „Oprava preklepu“ (bez vytvoření nového commitu navíc).

*Ukažte:* `git log --oneline` s jediným commitem a novou zprávou.

---

### D12.2 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte repozitář s jedním commitem se zprávou „Pridan soubor“ a pak zprávu tohoto commitu změňte na „Uprava vypisu“ (bez vytvoření nového commitu navíc).

*Ukažte:* `git log --oneline` s jediným commitem a novou zprávou.

---

### D12.3 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte repozitář s jedním commitem se zprávou „Zakladni struktura“ a pak zprávu tohoto commitu změňte na „Doplnen komentar“ (bez vytvoření nového commitu navíc).

*Ukažte:* `git log --oneline` s jediným commitem a novou zprávou.

---

### D12.4 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte repozitář s jedním commitem se zprávou „Start projektu“ a pak zprávu tohoto commitu změňte na „Zmena textu“ (bez vytvoření nového commitu navíc).

*Ukažte:* `git log --oneline` s jediným commitem a novou zprávou.

---

### D12.5 ⚑ · Git Bash · ~4 min

V `sandbox` vytvořte repozitář s jedním commitem se zprávou „Init projektu“ a pak zprávu tohoto commitu změňte na „Drobna uprava“ (bez vytvoření nového commitu navíc).

*Ukažte:* `git log --oneline` s jediným commitem a novou zprávou.

---

### D13.1 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/spolecny` (je to klon) změňte soubor `ukoly.txt` a ukažte změnu pomocí `git status` a `git diff`.

*Ukažte:* Oba výstupy.

---

### D13.2 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/spolecny` (je to klon) změňte soubor `README.md` a ukažte změnu pomocí `git status` a `git diff`.

*Ukažte:* Oba výstupy.

---

### D14 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` smažte soubor `hrac.py` a pak ho pomocí gitu obnovte.

*Ukažte:* `git status` po smazání a po obnovení.

---

### D15 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` odložte necommitnutou změnu v `calc.py` pomocí stash, přepněte se na větev `experiment`, vraťte se na `master` a změnu obnovte.

*Ukažte:* `git status` po stash a po obnovení.

---

### D16 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` odložte všechny rozpracované změny včetně nového souboru `poznamky.txt` a ukažte, že je pracovní adresář čistý a co je v seznamu odložených změn.

*Ukažte:* `git status` a `git stash list`.

---

