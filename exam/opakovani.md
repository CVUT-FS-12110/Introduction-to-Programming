# Opakování ke zkoušce

Shrnutí toho nejdůležitějšího ze semestru. Není to náhrada slajdů ani
komentovaných příkladů, ale kontrolní seznam: když rozumíte všemu níže,
jste na zkoušku připraveni.

---

## 1. Kompilace, interpretace, IDE, Git

### Pojmy

| Pojem | Význam |
| --- | --- |
| **Algoritmus** | obecný, konečný a jednoznačný postup řešení úlohy |
| **Program** | zápis algoritmu v programovacím jazyce, který lze provést počítačem |
| **Překladač (kompilátor)** | převede zdrojový kód do nižší podoby (objektový / strojový kód) *před* spuštěním |
| **Linker** | spojí objektové soubory a knihovny do výsledného spustitelného programu |
| **Interpret** | program při běhu průběžně čte a provádí (Python: zdrojový kód → bytecode → virtuální stroj) |
| **Běhové prostředí (runtime)** | prostředí a služby, které program využívá při běhu |
| **IDE** | integrované prostředí: editor + spouštění + ladění + další nástroje (VS Code) |

### Git – základní workflow

```text
pracovní složka ──git add──▶ staging area ──git commit──▶ místní repozitář ──git push──▶ vzdálený repozitář
                                                                          ◀──git pull───
```

| Příkaz | Co dělá |
| --- | --- |
| `git init` | založí nový repozitář v aktuální složce |
| `git clone <url>` | zkopíruje vzdálený repozitář včetně historie |
| `git status` | stav pracovní složky a staging area |
| `git add <soubor>` | připraví změny do příštího commitu |
| `git commit -m "zpráva"` | uloží připravené změny jako commit |
| `git log` (`--oneline`) | historie commitů |
| `git diff` | rozdíly, které ještě nejsou připravené |
| `git branch <jméno>` / `git switch <jméno>` | vytvoření / přepnutí větve |
| `git merge <větev>` | začlenění jiné větve do aktuální |
| `git push` / `git pull` | odeslání místních commitů / stažení a začlenění vzdálených |

- **Commit** = pojmenovaný záznam připravených změn v historii.
- **Větev** = samostatná linie vývoje.
- **Konflikt** nastane, když Git sám nedokáže spojit neslučitelné úpravy
  *stejné části* souboru. Řešení: upravit soubor, odstranit značky
  `<<<<<<<`, `=======`, `>>>>>>>`, pak `git add` a `git commit`.
- `.gitignore` = soubory, které Git nemá sledovat (`.venv/`, `__pycache__/`).

---

## 2. Návrh algoritmů a vývojové diagramy

Notace vývojového diagramu (ČSN ISO 5807):

| Tvar | Význam |
| --- | --- |
| ovál | Začátek / Konec |
| obdélník | příkaz (přiřazení, výpočet) |
| kosočtverec | podmínka, větve **Ano / Ne** |
| rovnoběžník | vstup / výstup |

```mermaid
flowchart TD
    S([Začátek]) --> I[/Načti n/]
    I --> C{n > 0 ?}
    C -->|Ano| A[n = n - 1]
    A --> C
    C -->|Ne| O[/Vypiš n/]
    O --> E([Konec])
```

- Šipka zpět nad podmínku = **cyklus**. Podmínka nahoře → `while`.
- U diagramu umět: určit výstup pro daný vstup, přiřadit k němu správný kód.
- **Časová složitost** (odhad, jak roste počet kroků s velikostí vstupu `n`):
  - jeden průchod seznamem → `O(n)`
  - dva cykly **za sebou** → `O(n)` (`n + n`)
  - dva cykly **vnořené** → `O(n²)`
  - opakované půlení (binární vyhledávání) → `O(log n)`

---

## 3. Datové typy a vstup/výstup

### Základní typy

| Typ | Příklad | Pozor |
| --- | --- | --- |
| `int` | `42`, `-7` | libovolně velké |
| `float` | `3.14`, `1e-3` | nepřesné: `0.1 + 0.2 == 0.3` je `False` → porovnávat s tolerancí |
| `bool` | `True`, `False` | `False` jsou: `0`, `0.0`, `""`, `[]`, `None`; `"0"` je `True` |
| `str` | `"text"` | neměnný; `"3" * 2 == "33"` |
| `None` | `None` | „žádná hodnota“; testovat `is None`, ne `== 0` |

### Operátory, na které se často ptáme

```python
7 / 2    # 3.5   – dělení vrací vždy float (i 4 / 2 == 2.0)
7 // 2   # 3     – celočíselné dělení (zaokrouhluje dolů: -7 // 2 == -4)
7 % 3    # 1     – zbytek po dělení (sudost: x % 2 == 0)
2 ** 3   # 8     – mocnina
```

### Převody typů

```python
int("7")      # 7
int(3.9)      # 3      – useknutí, ne zaokrouhlení
int("3.9")    # ValueError
float("2.5")  # 2.5
str(10) + "5" # "105"
"10" + 5      # TypeError
"10" < "9"    # True   – řetězce se porovnávají znak po znaku, ne číselně
```

`input()` vrací **vždy `str`** – před počítáním převést: `n = int(input())`.

### Kontejnery

| Typ | Zápis | Měnitelný | Pořadí | Typické použití |
| --- | --- | --- | --- | --- |
| `list` | `[1, 2, 3]` | ano | ano | posloupnost, kterou měníme |
| `tuple` | `(1, 2)` | ne | ano | pevná skupina hodnot, návrat více hodnot z funkce |
| `set` | `{1, 2}` | ano | ne | unikátní prvky, test příslušnosti |
| `dict` | `{"a": 1}` | ano | ano (vložení) | dvojice klíč → hodnota |

```python
s = "Python"
s[0], s[-1], s[1:4], s[::-1]   # 'P', 'n', 'yth', 'nohtyP'
# indexy od 0; poslední je -1; řez [od:do] – "do" se nezahrnuje
```

**Aliasing** – přiřazení seznam nekopíruje:

```python
a = [1, 2]
b = a          # b je jiné jméno pro TENTÝŽ seznam
b.append(3)
print(a)       # [1, 2, 3]
c = a.copy()   # skutečná (mělká) kopie
```

**`append` vs. `extend`:**

```python
x = [1, 2]; x.extend([3, 4])   # [1, 2, 3, 4]    – přidá prvky
y = [1, 2]; y.append([3, 4])   # [1, 2, [3, 4]]  – přidá jeden prvek (seznam)
```

Metody `list.sort()`, `list.append()` apod. mění seznam a **vracejí `None`**:
`x = x.sort()` je chyba. `sorted(x)` vrací nový seznam.

---

## 4. Podmínky a cykly

```python
if x > 0:
    ...
elif x == 0:   # testuje se jen, když předchozí podmínka neplatila
    ...
else:
    ...
```

- Logické operátory `and`, `or`, `not`; řetězení `0 <= x <= 10`.
- `=` je přiřazení, `==` porovnání.
- Pozor na **ostré vs. neostré** nerovnosti (`<` vs. `<=`) u mezních hodnot.

### `for` vs. `while`

- `for` – procházíme **předem danou** posloupnost (seznam, řetězec, `range`).
- `while` – opakování řídí **podmínka**, počet kroků předem neznáme.
  Tělo musí podmínku měnit, jinak vzniká **nekonečný cyklus**.

```python
list(range(5))         # [0, 1, 2, 3, 4]   – horní mez se nezahrnuje
list(range(1, 10, 3))  # [1, 4, 7]
list(range(5, 0, -1))  # [5, 4, 3, 2, 1]
for i in range(len(seznam)):   # když potřebujeme index
for i, prvek in enumerate(seznam):   # index i prvek najednou
```

- `break` – ukončí nejvnitřnější cyklus; `continue` – přeskočí na další průchod.
- Vnořený cyklus: vnitřní proběhne celý při **každém** průchodu vnějšího.

### Typické vzory

```python
total = 0                 # součet – inicializace PŘED cyklem
for x in data:
    total += x

count = 0                 # počítadlo
for x in data:
    if x > 0:
        count += 1

best = data[0]            # maximum – začít prvním prvkem, ne nulou
for x in data[1:]:
    if x > best:
        best = x

found = False             # logický příznak
for x in data:
    if x == target:
        found = True
        break
```

List comprehension a ternární operátor:

```python
squares = [x * x for x in data if x > 0]
label = "sudé" if n % 2 == 0 else "liché"
```

### Trasování

U otázek „co program vypíše“ si dělejte **tabulku proměnných** – řádek
za každý průchod cyklem. Nehádejte, krokujte.

---

## 5. Funkce

```python
def average(numbers, digits=2):       # parametr s výchozí hodnotou
    """Return the average of numbers rounded to digits."""
    if len(numbers) == 0:
        return None
    return round(sum(numbers) / len(numbers), digits)

result = average([1, 2, 4])           # argumenty předané pozičně
result = average([1, 2, 4], digits=1) # pojmenovaný argument
```

- **Parametr** je v definici, **argument** je hodnota při volání.
- `return` funkci **okamžitě ukončí** a vrátí hodnotu. Kód za ním se neprovede.
- Funkce bez `return` (nebo když na něj nedojde) vrací **`None`**.
- **`print` ≠ `return`**: `print` jen vypíše, volající s výsledkem nemůže dál pracovat.
- Více hodnot: `return a, b` vrací `tuple`; rozbalení `x, y = f()`.

### Rozsah platnosti (scope)

```python
counter = 0
def increment():
    counter = 5      # nová LOKÁLNÍ proměnná, globální se nemění
increment()
print(counter)       # 0
```

- Proměnné vytvořené ve funkci jsou lokální a po skončení funkce zanikají.
- Globální proměnné nepoužívat ke komunikaci mezi funkcemi – předávat
  data **parametry a návratovými hodnotami**.
- Seznam předaný do funkce **není kopie**: `append` uvnitř funkce změní
  seznam i u volajícího.
- **Měnitelná výchozí hodnota** je past:

```python
def add(item, items=[]):   # seznam vznikne jen jednou, při definici
    items.append(item)
    return items
add(1); add(2)             # [1, 2]  – druhé volání vidí i první prvek
# správně: items=None a uvnitř  if items is None: items = []
```

---

## 6. Úvod do OOP

```python
class Account:
    bank = "PROGBank"                  # atribut TŘÍDY – sdílí všechny instance

    def __init__(self, owner, balance=0):
        self.owner = owner             # atributy INSTANCE
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount

class SavingsAccount(Account):         # dědičnost
    def __init__(self, owner, balance=0, rate=0.01):
        super().__init__(owner, balance)
        self.rate = rate

    def add_interest(self):
        self.balance += self.balance * self.rate

a = Account("Eva")                     # vytvoření instance volá __init__
a.deposit(100)                         # Python dosadí a jako self
```

- **Třída** = předpis; **objekt (instance)** = konkrétní věc vytvořená podle třídy.
- `self` = instance, na které se metoda volá. Zapomenuté `self.` → lokální
  proměnná, atribut se nezmění (nebo `NameError`).
- Každá instance má **vlastní** atributy; dvě instance jsou nezávislé.
- **Dědičnost**: potomek přebírá atributy a metody předka, může je
  **přepsat**; `super()` volá verzi předka.
- UML diagram tříd: název / atributy / metody; dědičnost = šipka
  s prázdným trojúhelníkem od potomka k předkovi.

---

## 7.–11. Navazující témata (stručně)

**Soubory**

```python
from pathlib import Path

path = Path("data") / "input.txt"
with open(path, "r", encoding="utf-8") as f:   # with soubor vždy zavře
    for line in f:
        line = line.strip()                     # odstraní i '\n'
```

Režimy: `"r"` čtení, `"w"` zápis (**přepíše** soubor), `"a"` přidání na
konec, `"b"` binárně. Chybějící soubor → `FileNotFoundError`
(`try` / `except`). Relativní cesta se vztahuje k **aktuální složce
terminálu**, ne ke složce skriptu.

**Knihovny a virtuální prostředí**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1          # Git Bash: source .venv/Scripts/activate
python -m pip install requests
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

Modul = soubor `.py`; balíček = složka modulů (`__init__.py`);
závislost = knihovna, kterou projekt potřebuje. Docstring popisuje,
**co** funkce dělá; typové nápovědy (`def f(x: int) -> str:`) Python
za běhu nekontroluje.

**Serializace** – JSON (`json.dump` / `json.load`): čitelný, stromová
data, klíče jsou vždy řetězce. CSV (`csv.reader` / `csv.DictReader`):
tabulka, vše se načte jako `str`. `pickle`: binární, jen pro Python,
**nikdy nenačítat z nedůvěryhodného zdroje**.

**Testování (pytest)**

```python
import pytest
from average import average

def test_average_basic():
    numbers = [2, 4, 6]              # Arrange
    result = average(numbers)       # Act
    assert result == 4              # Assert

def test_float():
    assert 0.1 + 0.2 == pytest.approx(0.3)

def test_error():
    with pytest.raises(ValueError):
        int("abc")
```

Testovat běžné, **hraniční** (prázdný seznam, 0, jeden prvek, mezní
hodnoty) a chybové případy. Procházející testy neznamenají správný
program – ověřují jen to, co testují.

**Profilování** – nejdřív měřit, pak optimalizovat. `time.perf_counter`
pro hrubé měření, `timeit` pro malé úseky, `cProfile` pro nalezení
úzkého hrdla (`tottime` = čas ve funkci samotné, `cumtime` = včetně
volaných funkcí). Před optimalizací mít testy.

---

## 8. Jak hledat chyby v kódu

### Postup

1. **Přečtěte zadání a příklad.** Spočítejte si očekávaný výstup ručně.
2. **Syntaxe** – projeďte program řádek po řádku: dvojtečky, závorky,
   uvozovky, odsazení, `=` vs. `==`.
3. **Běhové chyby** – typy (`str` vs. `int`), indexy mimo rozsah, dělení
   nulou, volání metody na `None`.
4. **Logika** – odtrasujte program na příkladu ze zadání a porovnejte
   s očekávaným výstupem. Pak zkuste **mezní případy** ze zadání
   (prázdný vstup, hodnota přesně na hranici).
5. U každé chyby řekněte: **který řádek, proč je to chyba, co se stane**
   (výjimka / špatný výsledek a jaký) a **jak to opravit**.

> „Je tam `//` místo `/`“ nestačí. Správně: „`//` je celočíselné dělení,
> průměr 7 a 8 vyjde 7 místo 7.5, takže student s průměrem 7.5 a limitem
> 7.5 neuspěje. Oprava: `/`.“

### Katalog typických chyb

| Kategorie | Chyba | Důsledek |
| --- | --- | --- |
| syntaxe | chybí `:` za `def` / `if` / `for` / `while` | `SyntaxError`, program se nespustí |
| syntaxe | `if x = 5:` | `SyntaxError` |
| syntaxe | špatné odsazení | `IndentationError` nebo kód v jiném bloku |
| typy | počítání s `str` z `input()` / ze souboru bez převodu | `TypeError` nebo spojování řetězců místo sčítání |
| typy | `/` vs. `//` | ztráta desetinné části / `float` tam, kde má být `int` |
| typy | `round` / `int` zaměněno | useknutí místo zaokrouhlení |
| mez | `<` místo `<=` (a naopak) | mezní hodnota se špatně (ne)započítá |
| mez | `range(len(x) - 1)`, `range(1, n)` | vynechaný první / poslední prvek |
| mez | `x[len(x)]` | `IndexError` (poslední je `x[len(x) - 1]` = `x[-1]`) |
| inicializace | počítadlo / součet nastavené **uvnitř** cyklu | po každém průchodu se vynuluje |
| inicializace | maximum začíná na `0` | u samých záporných čísel špatný výsledek |
| inicializace | příznak `found` se nenastaví zpět / nastaví se špatně | špatný výsledek pro další prvky |
| návrat | `return` uvnitř cyklu | funkce skončí po prvním prvku |
| návrat | chybí `return` / je tam `print` | volající dostane `None` |
| návrat | vrací `0` místo `None` pro „není výsledek“ | nelze rozlišit skutečnou nulu |
| seznamy | `append` vs. `extend` | rozbitá vnořená struktura |
| seznamy | do výsledku se ukládá hodnota místo indexu (nebo naopak) | výstup neodpovídá zadání |
| seznamy | změna vstupního seznamu, když se nemá měnit | vedlejší efekt u volajícího |
| seznamy | `x = x.sort()` | `x` je `None` |
| `None` | `if hodnota:` místo `if hodnota is not None:` | `0`, `0.0`, `""` se chovají jako „chybí“ |
| funkce | volání se špatným pořadím / počtem argumentů | `TypeError` nebo prohozené hodnoty |
| funkce | výsledek funkce se nepoužije (`f(x)` místo `y = f(x)`) | výpočet se zahodí |
| cykly | `while` bez změny podmínky | nekonečný cyklus |
| cykly | záměna proměnné vnějšího a vnitřního cyklu (`i` / `j`) | čtení špatného prvku |

---

## 9. Rychlý test na zahřátí

Co program vypíše? Nejdřív si odpovězte, pak rozbalte.

```python
a = [3, 1, 2]
b = a
b.append(0)
print(len(a), a[-1])
```

<details><summary>Řešení</summary>

`4 0` – `a` i `b` odkazují na stejný seznam.

</details>

```python
i = 0
while i < 10:
    i += 3
print(i)
```

<details><summary>Řešení</summary>

`12` – podmínka se kontroluje před průchodem: 0 → 3 → 6 → 9 → 12.

</details>

```python
def check(n):
    if n > 0:
        return "kladné"

print(check(-1))
```

<details><summary>Řešení</summary>

`None` – pro `n <= 0` funkce nedojde k `return`.

</details>

```python
print(7 // 2, 7 / 7, int(3.9), "10" < "9", bool("0"))
```

<details><summary>Řešení</summary>

`3 1.0 3 True True`

</details>

```python
for k in range(3):
    pass
print(k)
```

<details><summary>Řešení</summary>

`2` – proměnná cyklu po jeho skončení drží poslední hodnotu.

</details>

```python
total = 0
for row in [[1, 2], [3], []]:
    for x in row:
        total += x
    print(total, end=" ")
```

<details><summary>Řešení</summary>

`3 6 6` – `print` je ve vnějším cyklu, `total` se nenuluje.

</details>

---

## Kde dál procvičovat

- [Ukázková úloha na hledání chyb](sample_sheet.pdf)
- Praktické úlohy pro terminál, Git, venv a testy: [practical-scenarios/](practical-scenarios/)
- Domácí přípravy a komentované příklady jednotlivých [témat](../README.md)
