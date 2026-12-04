# J – Virtuální prostředí a pip

python -m pip install/freeze, requirements.txt, pydoc; venv (nad rámec).

> **Konvence:** `sandbox` je cvičná složka ve vaší domovské složce (Git Bash/WSL: `~/sandbox`, CMD: `%USERPROFILE%\sandbox`). Ve WSL pište místo `python` příkaz `python3`. „N-tý commit od konce“: nejnovější commit je první. ⚑ = rozšiřující úloha nad rámec probrané látky. Každou úlohu ukažte cvičícímu.

### J01.1 ⚑ · Git Bash · ~2 min

Ve složce `sandbox/muj-venv` vytvořte virtuální prostředí `.venv` a aktivujte ho. Ukažte, že je aktivní.

*Ukažte:* Prompt s `(.venv)`.

---

### J01.2 ⚑ · CMD · ~2 min

Ve složce `sandbox/venv-test` vytvořte virtuální prostředí `.venv` a aktivujte ho. Ukažte, že je aktivní.

*Ukažte:* Prompt s `(.venv)`.

---

### J02 ⚑ · libovolný terminál · ~2 min

Ve venv z předchozího kroku (nebo nově vytvořeném) vypište nainstalované balíčky.

*Ukažte:* Výstup `python -m pip list`.

---

### J03 ⚑ · libovolný terminál · ~4 min

Spusťte `sandbox/venv-projekt/app.py`. Selže? Vytvořte v té složce venv, nainstalujte závislosti z `requirements.txt` a spusťte znovu.

*Ukažte:* Chybu před a funkční běh po.

---

### J04.1 ⚑ · Git Bash · ~2 min

Aktivujte libovolný venv a zjistěte, který `python` se teď spouští. Porovnejte se stavem před aktivací.

*Ukažte:* Oba výpisy.

---

### J04.2 ⚑ · CMD · ~2 min

Aktivujte libovolný venv a zjistěte, který `python` se teď spouští. Porovnejte se stavem před aktivací.

*Ukažte:* Oba výpisy.

---

### J05.1 · libovolný terminál · ~4 min

Nainstalujte balíček `requests` a uložte seznam nainstalovaných balíčků do `requirements.txt`.

*Ukažte:* Obsah `requirements.txt`.

---

### J05.2 · libovolný terminál · ~4 min

Nainstalujte balíček `colorama` a uložte seznam nainstalovaných balíčků do `requirements.txt`.

*Ukažte:* Obsah `requirements.txt`.

---

### J05.3 · libovolný terminál · ~4 min

Nainstalujte balíček `rich` a uložte seznam nainstalovaných balíčků do `requirements.txt`.

*Ukažte:* Obsah `requirements.txt`.

---

### J05.4 · libovolný terminál · ~4 min

Nainstalujte balíček `tqdm` a uložte seznam nainstalovaných balíčků do `requirements.txt`.

*Ukažte:* Obsah `requirements.txt`.

---

### J06 · libovolný terminál · ~2 min

Zjistěte, jakou verzi má `pip` a ke kterému Pythonu patří.

*Ukažte:* Výstup.

---

### J07 ⚑ · libovolný terminál · ~2 min

Aktivujte venv a pak ho deaktivujte. Ukažte, podle čeho poznáte, že už aktivní není.

*Ukažte:* Prompt před a po.

---

### J08 ⚑ · Git Bash · ~4 min

V repozitáři `sandbox/projekty/hra` vytvořte venv `.venv`. Co ukáže `git status`? Zařiďte, aby ho git ignoroval.

*Ukažte:* `git status` před a po úpravě `.gitignore`.

---

### J09 ⚑ · libovolný terminál · ~2 min

Zjistěte, kam na disk je nainstalovaný balíček `pip` a jakou má verzi.

*Ukažte:* Výstup `python -m pip show`.

---

### J10 · libovolný terminál · ~2 min

Nainstalujte pytest tak, aby bylo zřejmé, ke kterému Pythonu se instaluje, a ověřte jeho verzi.

*Ukažte:* Výstup instalace a verze.

---

### J11.1 · libovolný terminál · ~2 min

Bez internetu zobrazte v terminálu dokumentaci k modulu `math`.

*Ukažte:* Zobrazenou dokumentaci.

---

### J11.2 · libovolný terminál · ~2 min

Bez internetu zobrazte v terminálu dokumentaci k funkci `math.sqrt`.

*Ukažte:* Zobrazenou dokumentaci.

---

### J11.3 · libovolný terminál · ~2 min

Bez internetu zobrazte v terminálu dokumentaci k třídě `pathlib.Path`.

*Ukažte:* Zobrazenou dokumentaci.

---

### J11.4 · libovolný terminál · ~2 min

Bez internetu zobrazte v terminálu dokumentaci k funkci `print`.

*Ukažte:* Zobrazenou dokumentaci.

---

