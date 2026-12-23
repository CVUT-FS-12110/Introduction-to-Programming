# Domácí příprava: první měření a první profil

Cílem je přijít na cvičení s vlastními prvními měřeními a se soubory, se
kterými tam budete pracovat. Počítejte asi se 45 minutami. Pracujte ve
svém editoru v nové složce; nic kromě Pythonu instalovat nemusíte,
`timeit` i `cProfile` jsou součástí standardní knihovny.

Před každým měřením si **nejdřív zapište odhad**, teprve potom měřte.
Smyslem není trefit se, ale zjistit, kde vás intuice klame. Odhady
i výsledky zapisujte do souboru `odpovedi.md`.

Programy na této stránce **neopravujte** ani nezrychlujte. To přijde na
cvičení.

## Úkol 1: `in` na seznamu a na množině

Otázka: jak dlouho trvá zjistit, zda hodnota **není** v kolekci,
v závislosti na její velikosti a typu?

Napište `membership.py`, který pro velikosti 1 000, 10 000 a 100 000
vytvoří seznam `list(range(n))` a množinu `set(range(n))` a pomocí
`timeit.repeat` změří výraz `-1 in values` pro oba typy. Hodnota `-1`
v kolekci není, takže jde o nejhorší případ: seznam se musí projít celý.

- Vytvoření kolekce do měření nepatří; připravte ji předem a do
  `timeit.repeat` předejte buď funkci bez argumentů
  (`lambda: -1 in values`), nebo řetězec s parametrem
  `globals={"values": values}`.
- Použijte například `number=1000, repeat=5` a vypište **minimum**
  přepočtené na jeden test `in` v mikrosekundách.
- Výsledky vypište jako tabulku: velikost, čas pro seznam, čas pro
  množinu.

Před spuštěním si zapište: kolikrát se zpomalí test na seznamu, když
bude seznam desetkrát delší? A na množině?

## Úkol 2: jak roste čas

Uložte jako `duplicates.py`:

```python
"""Does a list contain some value more than once?"""

import random


def has_duplicates(values: list) -> bool:
    """Return True if any value occurs in the list more than once."""
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            if values[i] == values[j]:
                return True
    return False


def unique_values(n: int) -> list[int]:
    """Return n different integers in random order (the worst case)."""
    values = list(range(n))
    random.Random(42).shuffle(values)
    return values
```

Napište `measure_duplicates.py`, který změří `has_duplicates` pro
velikosti 500, 1 000, 2 000 a 4 000. Data připravte funkcí
`unique_values` (žádné duplicity, funkce tedy musí porovnat všechny
dvojice). Každou velikost změřte alespoň třikrát pomocí `perf_counter`
nebo `timeit.repeat` a použijte minimum. Ke každému řádku vypište i
poměr k předchozí velikosti.

Do `odpovedi.md` zapište:

1. Kolikrát se zvětší čas, když se vstup zdvojnásobí?
2. Jak dlouho by podle vašeho měření trvala funkce pro 100 000 hodnot?
   Odhad spočítejte, **nespouštějte** ho.
3. Proč je potřeba měřit na datech bez duplicit? Co byste naměřili na
   seznamu, kde jsou dvě stejné hodnoty hned na začátku?

## Úkol 3: první profil

Uložte jako `word_stats.py`:

```python
"""Word frequency statistics of a (generated) text."""

import random


def make_text(n_words: int, seed: int = 1) -> str:
    """Return a pseudo-random text with n_words words."""
    rng = random.Random(seed)
    syllables = ["ka", "to", "me", "ri", "no", "la", "pe", "su", "vy", "dl"]
    vocabulary = [
        "".join(rng.choices(syllables, k=rng.randint(1, 4))) for _ in range(3000)
    ]
    words = []
    for _ in range(n_words):
        word = rng.choice(vocabulary)
        if rng.random() < 0.1:
            word = word.capitalize()
        if rng.random() < 0.1:
            word += rng.choice(".,!?")
        words.append(word)
    return " ".join(words)


def normalize(word: str) -> str:
    """Return the word in lower case without punctuation."""
    return word.strip(".,!?").lower()


def tokenize(text: str) -> list[str]:
    """Split text into normalized words."""
    return [normalize(word) for word in text.split()]


def unique_words(words: list[str]) -> list[str]:
    """Return words in the order of their first appearance."""
    result = []
    for word in words:
        if word not in result:
            result.append(word)
    return result


def count_words(words: list[str]) -> dict[str, int]:
    """Return a dictionary word -> number of occurrences."""
    counts = {}
    for word in unique_words(words):
        counts[word] = words.count(word)
    return counts


def top_words(counts: dict[str, int], n: int) -> list[tuple[str, int]]:
    """Return the n most frequent words; ties keep the original order."""
    return sorted(counts.items(), key=lambda item: item[1], reverse=True)[:n]


def main() -> None:
    text = make_text(50_000)
    words = tokenize(text)
    counts = count_words(words)
    print(f"{len(words)} words, {len(counts)} different")
    for word, count in top_words(counts, 10):
        print(f"{word:>12} {count}")


if __name__ == "__main__":
    main()
```

Program nejdřív spusťte normálně a zkontrolujte, že vypíše počet slov
a deset nejčastějších. Pak si **před profilováním** zapište, která
funkce bude podle vás nejpomalejší a proč.

Spusťte program přes profiler, nejdřív s řazením podle vlastního času,
potom podle kumulativního:

```text
python -m cProfile -s tottime word_stats.py
python -m cProfile -s cumulative word_stats.py
```

Do `odpovedi.md` zapište:

1. Která položka má největší `tottime`? Odpovídá to vašemu odhadu?
   (Vestavěné metody se ve výpisu jmenují například
   `{method 'count' of 'list' objects}`.)
2. Která funkce z `word_stats.py` byla zavolána nejvíckrát? Je to
   problém? Rozhodněte podle čísel, ne podle pocitu.
3. Funkce `count_words` má malý `tottime`, ale velký `cumtime`. Co
   to znamená a které dvě položky tvoří většinu jejího `cumtime`?
4. Celkový čas pod profilerem (první řádek výpisu, „in … seconds“)
   porovnejte s časem běhu bez profileru. Ten změřte v samostatném
   skriptu `measure_word_stats.py`, který udělá `from word_stats import
   main` a obalí volání `main()` pomocí `perf_counter`; `word_stats.py`
   neměňte. Proč se časy liší?

### Co má být ve složce

- `membership.py` a jeho výstup: tabulka seznam vs. množina,
- `duplicates.py` a `measure_duplicates.py` s tabulkou časů a poměrů,
- `word_stats.py` beze změny a `measure_word_stats.py`,
- `odpovedi.md` s odhady, naměřenými hodnotami a odpověďmi.

### Na co se při kontrole zaměřit

- U úkolu 1: roste čas `in` na seznamu přibližně úměrně velikosti?
  A na množině? Pokud ne, nemáte v měření i vytváření kolekce?
- U úkolu 2: jsou vaše poměry blízko jedné hodnoty? Pokud skáčou,
  zkuste více opakování nebo zavřete ostatní programy.
- U úkolu 3: ukazuje vaše odpověď na otázku 1 konkrétní řádek profilu,
  nebo jen pocit?

### Smysl domácí přípravy

Před cvičením si vyzkoušíte:

- oddělit přípravu dat od měřeného úseku a měření opakovat,
- poznat z poměru časů, jak rychle roste práce s velikostí vstupu,
- spustit program přes `cProfile` a přečíst `ncalls`, `tottime`
  a `cumtime`,
- připravit si `duplicates.py` a `word_stats.py`, které na cvičení
  zrychlíte.
