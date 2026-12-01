# Komentované příklady: základní principy testování

Ve druhé polovině semestru smíte při řešení úloh používat AI. Tím se mění,
co je na programování těžké: napsat kód je levné, ale **vědět, co má kód
dělat, a ověřit, že to dělá**, zůstává na vás. Test je způsob, jak to
zapsat tak, aby to šlo kdykoli znovu spustit.

Projdeme stejnou cestu jako [výkladový notebook](../lecture/testing-fundamentals.ipynb),
jen rychleji a ve vlastním editoru místo v notebooku: od `assert` přes
pytest, hraniční případy, výjimky a třídy k fixturám, parametrizaci
a nakonec k měření času. Kód ze společného průchodu je ve složce
[`sample_work/`](sample_work/) ve stavu, ve kterém skončí na konci hodiny.

## Co byste měli po společném průchodu umět

- napsat test s `assert`, uložit ho do souboru `test_*.py` a spustit pytestem,
- přečíst výpis selhání a rozhodnout, zda je špatně test, nebo kód,
- strukturovat test podle vzoru Arrange–Act–Assert,
- navrhnout běžné, hraniční a chybové případy a porovnávat desetinná čísla
  s tolerancí,
- otestovat výjimky pomocí `pytest.raises`,
- zachytit nalezenou chybu regresním testem a zapsat případy parametrizací,
- otestovat třídu včetně změn jejího stavu a použít fixture,
- poznat slabé testy a vysvětlit, proč je AI splní doslova, a zadání přesto ne,
- změřit čas běhu, napsat test s časovým limitem a vědět, proč je nestabilní.

---

## 1. Od `assert` k pytestu

Python má klíčové slovo `assert`: když podmínka neplatí, program skončí
chybou `AssertionError`. Uložte jako `calculator.py`:

```python
def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a divided by b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b
```

Zkuste v interaktivním Pythonu:

```python
>>> from calculator import add
>>> assert add(2, 3) == 5
>>> assert add(2, 2) == 5
AssertionError
```

Druhý `assert` spadne, ale neřekne proč. Přesně tohle za nás dělá
**pytest**: asserty sesbírá, spustí a u selhání ukáže, co se porovnávalo.
Nainstalujte ho (`python -m pip install pytest`) a uložte `test_calculator.py`:

```python
from calculator import add


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-1, -1) == -2


def test_add_wrong_expectation():
    assert add(2, 2) == 5  # úmyslně špatně
```

Pytest sám najde soubory `test_*.py` a v nich funkce `test_*`. Spusťte
`python -m pytest -v` a výpis si přečtěte celý:

```text
    def test_add_wrong_expectation():
>       assert add(2, 2) == 5
E       assert 4 == 5
E        +  where 4 = add(2, 2)
```

Pytest ukáže řádek, obě hodnoty i to, odkud se vzaly. Pak otázka, která
je důležitější než pytest: **kdo má pravdu, test, nebo kód?** Tady zjevně
kód. V praxi to zjevné nebývá a právě tohle rozhodnutí za vás nikdo
neudělá. Kdo opraví test podle kódu, jen aby prošel, ověřil tím pouze,
že kód dělá to, co dělá. Očekávaná hodnota musí přijít **odjinud než ze
spuštění kódu**: ze zadání nebo z ručního výpočtu. Na slajdech se tomu
říká testovací orákulum.

### Jak testy v projektu leží

V reálném projektu testy žijí vedle kódu:

```text
my_project/
├── calculator.py
├── stats.py
└── tests/
    ├── test_calculator.py
    └── test_stats.py
```

Dnes pro jednoduchost necháme vše v jedné složce. Přepínače, které budete
používat nejčastěji:

| Příkaz | Co dělá |
| --- | --- |
| `python -m pytest` | spustí všechny testy ve složce a podsložkách |
| `python -m pytest -v` | vypíše název každého testu |
| `python -m pytest test_calculator.py` | jen jeden soubor |
| `python -m pytest -k add` | jen testy, které mají v názvu `add` |
| `python -m pytest -x` | zastaví se po prvním selhání |

---

## 2. Arrange–Act–Assert

Test má tři kroky: připravit data, zavolat funkci, ověřit výsledek.
Komentáře nejsou povinné, ale ze začátku pomáhají:

```python
def test_total_price_with_quantity():
    # Arrange: připrav data
    unit_price = 50
    quantity = 3

    # Act: zavolej testovanou funkci
    total = multiply(unit_price, quantity)

    # Assert: ověř výsledek
    assert total == 150
```

Když test selže, hned víte, ve které části hledat. Každý test ověřuje
jednu věc a jeho název říká, co se očekává.

---

## 3. Hraniční případy a desetinná čísla

Napsat test na běžný vstup je snadné. Skutečná hodnota testování je v tom,
že vás nutí přemýšlet o situacích, na které byste jinak zapomněli.
Uložte jako `stats.py`:

```python
def average(numbers: list[float]) -> float:
    """Return the arithmetic mean of numbers.

    Raises ValueError if numbers is empty.
    """
    if not numbers:
        raise ValueError("Cannot compute average of empty list")
    return sum(numbers) / len(numbers)
```

Při testování jakékoli funkce se ptejte:

| Otázka | Příklad pro `average` |
| --- | --- |
| Co když je vstup prázdný? | `[]` |
| Co když má jen jeden prvek? | `[42]` |
| Co s nulami a zápornými čísly? | `[0, 0, 0]`, `[-1, -2, -3]` |
| Co na hranici podmínky? | u známek přesně 90, přesně 0 |
| Co s desetinnými čísly? | `[0.1, 0.2, 0.3]` |

Testy pak přirozeně rozdělíte do tří skupin:

```python
import pytest

from stats import average


# --- běžné případy ---

def test_average_basic():
    assert average([1, 2, 3, 4, 5]) == 3.0


# --- hraniční případy ---

def test_average_single_element():
    assert average([42]) == 42.0


def test_average_negative_numbers():
    assert average([-1, -2, -3]) == -2.0


def test_average_with_zeros():
    assert average([0, 0, 0]) == 0.0


# --- chybové případy ---

def test_average_empty_list_raises():
    with pytest.raises(ValueError, match="empty"):
        average([])
```

### Desetinná čísla

```python
>>> 0.1 + 0.2 == 0.3
False
>>> 0.1 + 0.2
0.30000000000000004
```

Počítač ukládá desetinná čísla dvojkově a `0.1` v ní přesně zapsat nejde,
podobně jako 1/3 v desítkové soustavě. Test `average([0.1, 0.2, 0.3]) == 0.2`
proto může selhat, přestože je matematicky správně. Pro desetinná čísla
porovnáváme s tolerancí:

```python
def test_average_float_inputs():
    assert average([0.1, 0.2, 0.3]) == pytest.approx(0.2)
```

Pravidlo: vrací-li funkce `float`, porovnávejte přes `pytest.approx`.

---

## 4. Výjimky jsou součást zadání

Když docstring říká „Raises ValueError if b is zero“, je to slib, který
funkce dává. Testujeme ho stejně jako návratovou hodnotu. Tři stupně:

```python
import pytest

from calculator import divide


def test_divide_by_zero_raises():
    """Stačí typ výjimky."""
    with pytest.raises(ValueError):
        divide(10, 0)


def test_divide_by_zero_message():
    """match ověří i text zprávy (je to regulární výraz)."""
    with pytest.raises(ValueError, match="divide by zero"):
        divide(10, 0)


def test_divide_valid_input_no_exception():
    """Důležité je i to, že na platném vstupu výjimka NENÍ."""
    assert divide(10, 2) == 5.0
```

Test musí chtít **konkrétní** výjimku. Kdyby `divide` kontrolu neměla,
spadla by na `ZeroDivisionError` a test s `ValueError` by správně selhal:
funkce neplní, co slibuje.

### Vlastní výjimka

V reálném kódu si často definujeme vlastní typ výjimky, aby bylo jasné,
co selhalo. Uložte jako `validator.py`:

```python
class ValidationError(Exception):
    """Raised when an input value is out of the allowed range."""

    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def validate_age(age: int) -> int:
    """Return age if it is between 0 and 150, otherwise raise ValidationError."""
    if age < 0:
        raise ValidationError("age", "must be non-negative")
    if age > 150:
        raise ValidationError("age", "unreasonably high value")
    return age
```

Přes `as` se dostaneme k objektu výjimky a jejím atributům:

```python
def test_negative_age_exception_details():
    with pytest.raises(ValidationError) as exc_info:
        validate_age(-5)

    assert exc_info.value.field == "age"
    assert "non-negative" in exc_info.value.message


def test_boundary_ages_are_valid():
    assert validate_age(0) == 0
    assert validate_age(150) == 150
```

---

## 5. Hledání chyby: regresní test a parametrizace

Následující funkce vypadá v pořádku a na běžná slova funguje. Uložte jako
`palindrome.py`:

```python
def is_palindrome(text: str) -> bool:
    """Return True if text reads the same forwards and backwards.

    The comparison ignores spaces and letter case.
    """
    cleaned = text.replace(" ", "")
    return cleaned == cleaned[::-1]
```

Porovnejte docstring s kódem. Slibuje, že na velikosti písmen nezáleží,
kód s ní ale nic nedělá. Postup ze slajdů:

1. **Chybu zopakujeme testem** (na slajdech „reprodukujeme“):

   ```python
   def test_is_palindrome_ignores_letter_case():
       assert is_palindrome("Racecar") is True
   ```

2. **Ověříme, že test na starém kódu selže.** Pokud by prošel, netestuje
   to, co si myslíme.
3. **Opravíme funkci**: `cleaned = text.replace(" ", "").lower()`.
4. **Test necháme v souboru.** Až někdo funkci za půl roku přepíše, chyba
   se nevrátí nepozorovaně. Takovému testu se říká regresní.

Všimněte si `is True` místo `== True`: funkce má vracet skutečný `bool`.

### Parametrizace: tabulka případů

Zbylé případy by byly pět skoro stejných testů. Pytest umí zapsat jeden
test a tabulku dat:

```python
@pytest.mark.parametrize(
    "text, expected",
    [
        ("racecar", True),
        ("hello", False),
        ("a", True),  # jeden znak
        ("", True),  # prázdný řetězec
        ("nurses run", True),  # mezery se ignorují
        ("A man a plan a canal Panama", True),  # velikost písmen
    ],
)
def test_is_palindrome_cases(text, expected):
    assert is_palindrome(text) is expected
```

Každý řádek pytest spustí a vypíše zvlášť (`-v` ukáže
`test_is_palindrome_cases[racecar-True]`). Tabulka má ještě jednu výhodu:
je na ní **vidět, co chybí**. Každý řádek zastupuje jednu skupinu vstupů,
které se mají chovat stejně (na slajdech „ekvivalenční třída“). Skupina
bez řádku není otestovaná.

---

## 6. Třída, stav objektu a fixture

U třídy netestujeme jen návratovou hodnotu, ale i **změnu stavu**. Uložte
jako `bank_account.py`:

```python
class BankAccount:
    """A bank account with deposits and withdrawals."""

    def __init__(self, owner: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("initial balance cannot be negative")
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> None:
        """Add amount to the balance. Raises ValueError if amount is not positive."""
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        """Remove amount from the balance.

        Raises ValueError if amount is not positive or exceeds the balance.
        """
        if amount <= 0:
            raise ValueError("withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount
```

Testy se přirozeně člení podle toho, co ověřují: vytvoření objektu,
každá metoda zvlášť (běžné chování, hranice, chyby), kombinace operací.
Každý test si vytváří **vlastní objekt**, aby na sobě testy nezávisely:

```python
def test_deposit_increases_balance():
    account = BankAccount("Alice", balance=100)
    account.deposit(50)
    assert account.balance == 150


def test_withdraw_more_than_balance_raises():
    account = BankAccount("Alice", balance=100)
    with pytest.raises(ValueError, match="insufficient"):
        account.withdraw(100.01)
    assert account.balance == 100  # stav se po chybě nezměnil
```

### Fixture

Řádek `account = BankAccount("Alice", balance=100)` se opakuje v každém
testu. **Fixture** je funkce označená `@pytest.fixture`, která připraví
objekt; pytest ji zavolá sám a výsledek předá testu podle názvu argumentu:

```python
@pytest.fixture
def funded_account():
    """Každý test dostane nový účet se zůstatkem 100."""
    return BankAccount("Alice", balance=100)


def test_deposit_increases_balance(funded_account):
    funded_account.deposit(50)
    assert funded_account.balance == 150


def test_withdraw_entire_balance_leaves_zero(funded_account):
    funded_account.withdraw(100)
    assert funded_account.balance == 0
```

Pytest fixture zavolá **pro každý test znovu**, takže test o vkladu
neovlivní test o výběru. Fixture pojmenujte popisně; její název se
objeví ve výpisu selhání.

### Fixture, kterou dostanete zadarmo: `tmp_path`

Když test potřebuje soubor, nechceme ho vytvářet ručně ani nechávat na
disku. Pytest má vestavěnou fixture `tmp_path`: dočasnou složku, kterou
po testu uklidí. Do `stats.py` přidejte:

```python
from pathlib import Path


def read_numbers_from_file(path: Path) -> list[float]:
    """Read numbers from a text file, one per line. Blank lines are skipped."""
    numbers = []
    with open(path, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line:
                numbers.append(float(line))
    return numbers
```

```python
def test_read_numbers_from_file(tmp_path):
    data_file = tmp_path / "numbers.txt"
    data_file.write_text("1\n2\n\n3\n", encoding="utf-8")

    assert read_numbers_from_file(data_file) == [1, 2, 3]
```

Test si **sám připraví vstup** a nezávisí na tom, co leží na disku.

---

## 7. Testy prošly, kód je špatně

Teď to nejdůležitější pro práci s AI. Zadání:

```python
def find_longest_word(sentence: str) -> str:
    """Return the longest word in sentence.

    Punctuation is ignored. If several words share the greatest length,
    the first one is returned. Raises ValueError if sentence has no words.
    """
```

Student napsal dva testy:

```python
def test_longest_word_at_the_end():
    assert find_longest_word("ahoj světe") == "světe"


def test_longest_word_is_last_of_three():
    assert find_longest_word("a bb ccc") == "ccc"
```

a poslal je AI s pokynem *„napiš funkci, která projde těmito testy“*.
Zkuste odhadnout, jaká nejkratší funkce oběma testy projde.

```python
def find_longest_word(sentence):
    return sentence.split()[-1]
```

Vrací poslední slovo. Oba testy projdou, protože v obou je nejdelší slovo
náhodou poslední. Takhle hloupou funkci vám AI typicky nedá, ale princip
platí: **model se snaží projít vašimi testy, ne splnit váš záměr.** Co
v testech není, to není zadáno.

Testy mají díry. Společně je zalátáme; u každého nového testu řekněte
nahlas, jakou díru zavírá:

```python
def test_longest_word_in_the_middle():
    assert find_longest_word("a nejdelší b") == "nejdelší"


def test_first_of_equally_long_words_wins():
    assert find_longest_word("kos pes") == "kos"


def test_punctuation_is_ignored():
    assert find_longest_word("Ahoj, světe!") == "světe"


def test_empty_sentence_raises_value_error():
    with pytest.raises(ValueError):
        find_longest_word("")
```

Každá věta docstringu má teď svůj test. Kdo píše testy, rozhoduje, co
program dělá.

Opačný směr je stejně zrádný: když necháte AI napsat testy k hotovému
kódu bez zadání, model popíše, co kód dělá, včetně chyb, a testy projdou
na první pokus. A když si necháte jedním dotazem vygenerovat funkci
**i** testy, mají oba výstupy stejný zdroj a stejné nepochopení zadání.
Z toho plyne, kde AI při testování skutečně pomáhá:

| Co | AI | Vy |
| --- | --- | --- |
| Zapsat testy podle tabulky případů | ano, je to rutina | zkontrolovat |
| Navrhnout případy, na které jste zapomněli | ano, ptejte se: *„Jaké hraniční případy mi chybí?“* | vybrat a rozhodnout |
| Určit očekávanou hodnotu | ne | ze zadání nebo ručně |
| Rozhodnout, zda je špatně test, nebo kód | ne | vždy vy |
| Napsat kód k hotovým testům | ano | spustit testy a přečíst výsledek |

Na cvičení si tuto situaci vyzkoušíte z druhé strany: dostanete slabé
testy a budete hledat kód, který jimi projde a je přesto špatně.

---

## 8. Měření času

Zatím jsme testovali, **co** funkce vrátí. Někdy nás zajímá i **jak
rychle**. Uložte jako `sorting.py`:

```python
def bubble_sort(data: list) -> list:
    """Sort using bubble sort (slow for large inputs)."""
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def builtin_sort(data: list) -> list:
    """Sort using Python's built-in sorted()."""
    return sorted(data)
```

Nejjednodušší měření je `time.perf_counter`: čas před, čas po, rozdíl.
Uložte jako `measure_sorting.py` a spusťte:

```python
import random
import time

from sorting import bubble_sort, builtin_sort

random.seed(42)  # pevný seed: pokaždé stejná data
data = [random.randint(0, 10000) for _ in range(5000)]

start = time.perf_counter()
result_bubble = bubble_sort(data)
bubble_time = time.perf_counter() - start

start = time.perf_counter()
result_builtin = builtin_sort(data)
builtin_time = time.perf_counter() - start

assert result_bubble == result_builtin  # oba musí dát totéž
print(f"bubble sort: {bubble_time:.3f} s, sorted(): {builtin_time:.6f} s")
```

Nejdřív se ptejte na správnost (oba výsledky se shodují), teprve pak
na rychlost. Z měření jde udělat test, který **selže, když je funkce
pomalejší, než smí být**:

```python
import random
import time

import pytest

from sorting import builtin_sort


@pytest.fixture
def random_data():
    random.seed(42)
    return [random.randint(0, 10000) for _ in range(5000)]


def test_builtin_sort_is_fast(random_data):
    start = time.perf_counter()
    result = builtin_sort(random_data)
    elapsed = time.perf_counter() - start

    assert result == sorted(random_data)
    assert elapsed < 0.5, f"trvalo {elapsed:.3f} s, limit je 0.5 s"
```

Zkuste limit dočasně změnit na `0.000001` a sledujte, jak test selže
a co vypíše. Pytest navíc měří každý test sám:
`python -m pytest --durations=3` vypíše tři nejpomalejší testy.

**Pozor:** čas běhu závisí na počítači, na tom, co na něm zrovna běží,
i na náhodě. Časový test proto dostává **velkorysý limit** (tady 0,5 s
na něco, co trvá milisekundy) a slouží jako pojistka proti výraznému
zpomalení, ne jako přesné měření. Test, který na stejném kódu jednou
projde a jednou ne, je horší než žádný.

---

## Shrnutí

Pracovní postup, který si odnášíte:

1. Test je `assert` v souboru `test_*.py`; pytest ho najde a při selhání
   ukáže obě hodnoty.
2. Očekávanou hodnotu určete **dřív**, než kód spustíte; při selhání
   rozhodněte, zda je špatně test, nebo kód.
3. Ke každé funkci: běžné, hraniční a chybové případy; `approx` na
   desetinná čísla, `raises` na výjimky.
4. Nalezenou chybu zachyťte regresním testem; podobné případy zapište
   parametrizací.
5. U tříd testujte změnu stavu; opakovanou přípravu dejte do fixture.
6. Když testy prošly, zeptejte se: jaký špatný kód by jimi taky prošel?
7. Rychlost měřte až po správnosti a s velkorysým limitem.

A k AI: model splní testy, které mu dáte, a popíše kód, který mu dáte.
Zadání, očekávané hodnoty a rozhodnutí při selhání jsou vaše práce.
Proto se učíte testovat.
