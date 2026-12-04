# F – Git vzdáleně

clone, remote, fetch, pull, push (na lokální „server“ v sandboxu).

> **Konvence:** `sandbox` je cvičná složka ve vaší domovské složce (Git Bash/WSL: `~/sandbox`, CMD: `%USERPROFILE%\sandbox`). Ve WSL pište místo `python` příkaz `python3`. „N-tý commit od konce“: nejnovější commit je první. ⚑ = rozšiřující úloha nad rámec probrané látky. Každou úlohu ukažte cvičícímu.

### F01.1 · Git Bash · ~2 min

Naklonujte veřejný repozitář `https://github.com/octocat/Hello-World.git` do složky `sandbox/klony` (složku vytvořte).

*Ukažte:* Naklonovanou složku a `git log --oneline -3` v ní.

---

### F01.2 · Git Bash · ~2 min

Naklonujte veřejný repozitář `https://github.com/octocat/Spoon-Knife.git` do složky `sandbox/klony` (složku vytvořte).

*Ukažte:* Naklonovanou složku a `git log --oneline -3` v ní.

---

### F02.1 · Git Bash · ~2 min

Naklonujte repozitář `sandbox/server/spolecny.git` do `sandbox/klony` tak, aby výsledná složka se jmenovala `muj-projekt`.

*Ukažte:* `ls sandbox/klony` a `git log --oneline` v klonu.

---

### F02.2 · Git Bash · ~2 min

Naklonujte repozitář `sandbox/server/spolecny.git` do `sandbox/klony` tak, aby výsledná složka se jmenovala `kopie`.

*Ukažte:* `ls sandbox/klony` a `git log --oneline` v klonu.

---

### F02.3 · Git Bash · ~2 min

Naklonujte repozitář `sandbox/server/spolecny.git` do `sandbox/klony` tak, aby výsledná složka se jmenovala `tymovy`.

*Ukažte:* `ls sandbox/klony` a `git log --oneline` v klonu.

---

### F02.4 · Git Bash · ~2 min

Naklonujte repozitář `sandbox/server/spolecny.git` do `sandbox/klony` tak, aby výsledná složka se jmenovala `pokus-klon`.

*Ukažte:* `ls sandbox/klony` a `git log --oneline` v klonu.

---

### F03 · Git Bash · ~2 min

Zjistěte, odkud byl naklonován repozitář `sandbox/projekty/spolecny`.

*Ukažte:* Příkaz a adresu remote.

---

### F04 · Git Bash · ~4 min

Repozitář `sandbox/projekty/spolecny` je klon „serveru“ `sandbox/server/spolecny.git`. Zjistěte, zda na serveru není novější commit, a pokud ano, stáhněte ho.

*Ukažte:* `git status` před a po stažení, `git log --oneline -1`.

---

### F05.1 · Git Bash · ~4 min

Naklonujte `sandbox/server/spolecny.git` do `sandbox/klony/push-test`, přidejte nový soubor `novy.txt`, commitněte a pushněte na server. Ověřte, že server commit má.

*Ukažte:* `git push` a `git log --oneline origin/master -1`.

---

### F05.2 · Git Bash · ~4 min

Naklonujte `sandbox/server/spolecny.git` do `sandbox/klony/muj-klon`, přidejte nový soubor `info.md`, commitněte a pushněte na server. Ověřte, že server commit má.

*Ukažte:* `git push` a `git log --oneline origin/master -1`.

---

### F06 ⚑ · Git Bash · ~2 min

V repozitáři `sandbox/projekty/spolecny` zjistěte, jaké větve existují na serveru (origin).

*Ukažte:* Příkaz a seznam.

---

### F07 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/spolecny` si vytvořte lokální větev ze serverové větve `dokumentace`, přepněte se na ni a ukažte soubor, který na `master` není.

*Ukažte:* `git branch` a obsah složky.

---

### F08.1 ⚑ · Git Bash · ~4 min

Vytvořte prázdnou složku `sandbox/primo-sem`, přejděte do ní a naklonujte do ní `sandbox/server/spolecny.git` tak, aby nevznikla žádná podsložka.

*Ukažte:* `ls -a` – v aktuální složce je přímo `.git` a soubory projektu.

---

### F08.2 ⚑ · Git Bash · ~4 min

Vytvořte prázdnou složku `sandbox/klon-tady`, přejděte do ní a naklonujte do ní `sandbox/server/spolecny.git` tak, aby nevznikla žádná podsložka.

*Ukažte:* `ls -a` – v aktuální složce je přímo `.git` a soubory projektu.

---

### F09 · Git Bash · ~4 min

`sandbox/projekty/fork` je klon vašeho forku (`sandbox/server/fork.git`). Přidejte repozitář vyučujícího `sandbox/server/upstream.git` jako vzdálený repozitář `upstream`, načtěte z něj změny, začleňte je do `master` a odešlete do svého forku.

*Ukažte:* `git remote -v` a `git log --oneline -3` po odeslání.

---

### F10 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/fork` přidejte vzdálený repozitář `upstream` s adresou `~/sandbox/server/upstream.git` a ověřte adresy obou vzdálených repozitářů.

*Ukažte:* Výstup `git remote -v` se 4 řádky.

---

### F11.1 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/spolecny` vytvořte větev `dev`, commitněte v ní nový soubor a odešlete ji na server tak, aby příště stačilo napsat jen `git push`.

*Ukažte:* Výstup push a `git branch -vv`.

---

### F11.2 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/spolecny` vytvořte větev `feature/pozdrav`, commitněte v ní nový soubor a odešlete ji na server tak, aby příště stačilo napsat jen `git push`.

*Ukažte:* Výstup push a `git branch -vv`.

---

### F11.3 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/spolecny` vytvořte větev `oprava-textu`, commitněte v ní nový soubor a odešlete ji na server tak, aby příště stačilo napsat jen `git push`.

*Ukažte:* Výstup push a `git branch -vv`.

---

### F12.1 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/spolecny` vytvořte anotovaný tag `v0.1` se zprávou popisující vydání a odešlete ho na server.

*Ukažte:* `git show v0.1` (autor, datum, zpráva) a výstup push.

---

### F12.2 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/spolecny` vytvořte anotovaný tag `v0.2.0` se zprávou popisující vydání a odešlete ho na server.

*Ukažte:* `git show v0.2.0` (autor, datum, zpráva) a výstup push.

---

### F12.3 · Git Bash · ~4 min

V repozitáři `sandbox/projekty/spolecny` vytvořte anotovaný tag `v1.0.0` se zprávou popisující vydání a odešlete ho na server.

*Ukažte:* `git show v1.0.0` (autor, datum, zpráva) a výstup push.

---

### F13.1 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/spolecny` změňte adresu `origin` na SSH adresu `git@github.com:student/spolecny.git` a ověřte ji.

*Ukažte:* Výstup `git remote -v`.

---

### F13.2 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/spolecny` změňte adresu `origin` na SSH adresu `git@github.com:jnovak/spolecny.git` a ověřte ji.

*Ukažte:* Výstup `git remote -v`.

---

### F13.3 · Git Bash · ~2 min

V repozitáři `sandbox/projekty/spolecny` změňte adresu `origin` na SSH adresu `git@github.com:progintro/spolecny.git` a ověřte ji.

*Ukažte:* Výstup `git remote -v`.

---

### F14 · Git Bash · ~2 min

Ověřte, že máte pro GitHub funkční SSH klíč, a ukažte, kde leží jeho veřejná část.

*Ukažte:* Uvítací hlášku GitHubu s vaším jménem a cestu k `.pub` souboru.

---

