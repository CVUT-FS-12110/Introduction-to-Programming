# G – Git větve

branch, switch, merge, porovnání větví.

> **Konvence:** `sandbox` je cvičná složka ve vaší domovské složce (Git Bash/WSL: `~/sandbox`, CMD: `%USERPROFILE%\sandbox`). Ve WSL pište místo `python` příkaz `python3`. „N-tý commit od konce“: nejnovější commit je první. ⚑ = rozšiřující úloha nad rámec probrané látky. Každou úlohu ukažte cvičícímu.

### G01.1 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` zjistěte, na jaké větvi jste a jaké další větve existují.

*Ukažte:* Výstup `git branch`.

---

### G01.2 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, na jaké větvi jste a jaké další větve existují.

*Ukažte:* Výstup `git branch`.

---

### G02 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` se přepněte na větev `vyvoj` a zjistěte, jaký soubor na ní přibyl oproti `master`. Pak se vraťte na `master`.

*Ukažte:* Výpis souborů na obou větvích.

---

### G03.1 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `oprava`, commitněte v ní libovolnou změnu a vraťte se na `master`. Ukažte, že na `master` změna není.

*Ukažte:* `git log --oneline --all --graph` a obsah souboru na `master`.

---

### G03.2 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `nova-funkce`, commitněte v ní libovolnou změnu a vraťte se na `master`. Ukažte, že na `master` změna není.

*Ukažte:* `git log --oneline --all --graph` a obsah souboru na `master`.

---

### G03.3 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `pokus`, commitněte v ní libovolnou změnu a vraťte se na `master`. Ukažte, že na `master` změna není.

*Ukažte:* `git log --oneline --all --graph` a obsah souboru na `master`.

---

### G03.4 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `vyvoj-ui`, commitněte v ní libovolnou změnu a vraťte se na `master`. Ukažte, že na `master` změna není.

*Ukažte:* `git log --oneline --all --graph` a obsah souboru na `master`.

---

### G03.5 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `test-vetev`, commitněte v ní libovolnou změnu a vraťte se na `master`. Ukažte, že na `master` změna není.

*Ukažte:* `git log --oneline --all --graph` a obsah souboru na `master`.

---

### G04 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` sloučte větev `vyvoj` do `master`. Jaký typ merge git provedl?

*Ukažte:* Výstup `git merge` a `git log --oneline`.

---

### G05.1 ⚑ · Git Bash · ~2 min

Zjistěte, jaké commity má větev `vyvoj` v repozitáři `sandbox/projekty/hra` navíc oproti `master`.

*Ukažte:* Příkaz a seznam commitů.

---

### G05.2 ⚑ · Git Bash · ~2 min

Zjistěte, jaké commity má větev `experiment` v repozitáři `sandbox/projekty/kalkulacka` navíc oproti `master`.

*Ukažte:* Příkaz a seznam commitů.

---

### G06.1 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `oprava` a hned ji zase smažte.

*Ukažte:* `git branch` před a po.

---

### G06.2 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `nova-funkce` a hned ji zase smažte.

*Ukažte:* `git branch` před a po.

---

### G06.3 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `pokus` a hned ji zase smažte.

*Ukažte:* `git branch` před a po.

---

### G06.4 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `vyvoj-ui` a hned ji zase smažte.

*Ukažte:* `git branch` před a po.

---

### G06.5 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `test-vetev` a hned ji zase smažte.

*Ukažte:* `git branch` před a po.

---

### G07 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` zjistěte, ze kterého commitu na `master` odbočuje větev `experiment`.

*Ukažte:* Příkaz a commit.

---

### G08 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/kalkulacka` (s necommitnutou změnou v `calc.py`) se pokuste přepnout na větev `experiment`. Co se stane a proč? Jak byste to vyřešili?

*Ukažte:* Chybovou hlášku a vysvětlení.

---

### G09 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/pozdrav` sloučte větev `formalni` do `master`. Konflikt vyřešte tak, aby program vypsal oba pozdravy (dva řádky), a merge dokončete.

*Ukažte:* Soubor bez konfliktních značek, běh programu a `git log --oneline --graph`.

---

### G10 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/pozdrav` začněte slučovat větev `formalni` do `master`. Když nastane konflikt, merge bezpečně zrušte a ověřte, že je repozitář v původním stavu.

*Ukažte:* Hlášku o konfliktu, příkaz pro zrušení a čistý `git status`.

---

### G11 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` přeneste na `master` pouze commit „Pridan nepritel“ z větve `vyvoj` (ne celou větev). Má přenesený commit stejný hash jako původní?

*Ukažte:* `git log --oneline --graph --all` a odpověď.

---

### G12.1 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` zrušte účinek commitu „Pridan hrac“ tak, aby zůstal v historii (nic se z historie nemaže).

*Ukažte:* `git log --oneline` a obsah složky.

---

### G12.2 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` zrušte účinek commitu „Pridan .gitignore“ tak, aby zůstal v historii (nic se z historie nemaže).

*Ukažte:* `git log --oneline` a obsah složky.

---

### G13.1 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `oprava` a rovnou se na ni přepněte – jednou pomocí `git switch`, podruhé (s větví `oprava2`) starší variantou příkazu.

*Ukažte:* `git branch`.

---

### G13.2 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `nova-funkce` a rovnou se na ni přepněte – jednou pomocí `git switch`, podruhé (s větví `nova-funkce2`) starší variantou příkazu.

*Ukažte:* `git branch`.

---

### G13.3 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `pokus` a rovnou se na ni přepněte – jednou pomocí `git switch`, podruhé (s větví `pokus2`) starší variantou příkazu.

*Ukažte:* `git branch`.

---

### G13.4 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `vyvoj-ui` a rovnou se na ni přepněte – jednou pomocí `git switch`, podruhé (s větví `vyvoj-ui2`) starší variantou příkazu.

*Ukažte:* `git branch`.

---

### G13.5 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/hra` vytvořte větev `test-vetev` a rovnou se na ni přepněte – jednou pomocí `git switch`, podruhé (s větví `test-vetev2`) starší variantou příkazu.

*Ukažte:* `git branch`.

---

