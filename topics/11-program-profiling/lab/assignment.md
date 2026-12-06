# Cvičení: měření, profilování a optimalizace

Cvičení je **samostatná práce na 90 minut**. Úlohy na sebe navazují a jsou
seřazené od nejjednodušších po nejtěžší. Nečeká se, že stihnete všechny;
pokračujte podle času a jistoty v předchozích krocích.

| Obtížnost | Co znamená |
|-----------|------------|
| ★ | měření s `timeit` a podrobné čtení profilu |
| ★★ | optimalizace pod ochranou testů a měření růstu času |
| ★★★ | profilování vlastního staršího programu |
| ★★★★ | posouzení optimalizace navržené AI včetně měřicího protokolu |

Budete potřebovat soubory z [domácí přípravy](../prework/assignment.md):
`duplicates.py`, `measure_duplicates.py`, `word_stats.py` a `odpovedi.md`.
Postup měření a profilování je podrobně v
[komentovaných příkladech](../seminar/seminar.md).

Pro celé cvičení platí:

- **nejdřív správnost, potom rychlost**: před každým porovnáním ověřte,
  že obě varianty dávají stejný výsledek,
- přípravu dat a výpisy (`print`) dejte mimo měřený úsek,
- každé měření opakujte a používejte minimum nebo medián,
- data generujte s pevným seedem, aby se varianty měřily na stejném vstupu,
- při měření nespouštějte nic náročného (kompilace, video, stahování),
- pro testy používejte pytest jako minule (`python -m pytest -v`),
- cokoli převezmete od AI, musíte umět vysvětlit a doložit měřením.

---

## Úloha 1 — Odhad, měření, rozhodnutí ★

Pro každou dvojici variant si **nejdřív zapište odhad**, která je
rychlejší a kolikrát. Potom ji změřte pomocí `timeit.repeat` na seznamu
`values = list(range(10_000))` (vytvořte ho v `setup`, ne v měřeném
výrazu) a výsledky zapište do tabulky. Varianty s cyklem je
nejjednodušší napsat jako funkce a měřit `lambda: squares_loop(values)`.

| | Varianta A | Varianta B |
|-|------------|------------|
| a | `sum(values)` | cyklus `for`, který přičítá do proměnné |
| b | `min(values)` | `sorted(values)[0]` |
| c | seznam druhých mocnin přes `append` v cyklu | totéž přes list comprehension |
| d | `values.count(5) > 0` | `5 in values` |

1. U každé dvojice nejdřív ověřte, že obě varianty vrací stejnou hodnotu.
2. Uveďte poměr časů B/A a čas jednoho provedení v mikrosekundách.
3. U dvojice b) měření zopakujte na náhodně zamíchaném seznamu
   (`random.Random(1).shuffle(values)` v `setup`). Změnil se výsledek?
   Co z toho plyne pro volbu testovacích dat?
4. U dvojice d) vysvětlete, proč je rozdíl tak velký. Změnil by se,
   kdybyste hledali `9_999` místo `5`?
5. Představte si program, který běží 2 s a pomalejší variantu z každé
   dvojice provede desetkrát. O kolik procent by se zrychlil, kdybyste ji
   nahradili rychlejší variantou? U kterých dvojic by to stálo za změnu
   kódu?

### Procvičuje

- oddělení přípravy dat od měřeného výrazu,
- volbu `number` a `repeat` u `timeit`,
- rozdíl mezi relativním zrychlením úseku a dopadem na celý program.

---

## Úloha 2 — Profil `word_stats.py` podrobně ★

V domácí přípravě jste profil `word_stats.py` jen vypsali. Teď ho
uložte a analyzujte pomocí `pstats`:

```text
python -m cProfile -o word_stats.prof word_stats.py
```

Napište `analyze_profile.py`, který profil načte (`pstats.Stats`),
vypíše deset nejdražších položek podle `tottime` a potom podle
`cumulative`, a nakonec vypíše, odkud se volá metoda `count` seznamu.
Argument `print_callers` je regulární výraz: `print_callers("count")`
najde i `count_words`, přesně jen metodu najde `print_callers("'count'")`.

Do `odpovedi.md` doplňte:

1. Kolik procent celkového času připadá na `list.count`, kolik na
   `unique_words` a kolik na generování textu (`make_text`)?
2. Pokud byste úplně odstranili čas `list.count`, kolik procent času by
   zbylo? Jaké je tedy **největší možné** zrychlení programu, když
   opravíte jen tuto jednu věc?
3. Které místo opravíte jako první a proč? Které nemá smysl opravovat?
4. Proč `unique_words` má velký `tottime`, i když nevolá žádnou drahou
   funkci? (Nápověda: co přesně dělá `word not in result`, když je
   `result` seznam?)

### Procvičuje

- práci s uloženým profilem a řazení podle různých sloupců,
- dohledání volajícího pomocí `print_callers`,
- odhad, kolik může oprava jednoho místa nejvýš přinést.

---

## Úloha 3 — Zrychlete `word_stats.py` beze změny výsledku ★★

1. Zkopírujte `word_stats.py` jako `word_stats_slow.py`. Tento soubor už
   neměňte: bude sloužit jako orákulum, se kterým porovnáváte.
2. **Než cokoli změníte**, napište `test_word_stats.py`:
   - test `normalize` na několika slovech (velká písmena, tečka,
     otazník, slovo bez interpunkce),
   - test `count_words` na ručně vytvořeném krátkém seznamu slov
     s ručně spočítanými počty,
   - test `top_words` na případu, kdy mají dvě slova stejný počet
     výskytů (zadání říká, že se zachová původní pořadí),
   - test, že `word_stats.count_words` a `word_stats_slow.count_words`
     dávají na `tokenize(make_text(5000))` **stejný slovník**.
   Na nezměněném kódu musí všechny testy projít.
3. Teprve teď optimalizujte `word_stats.py`, **jednu změnu po druhé**.
   Po každé změně spusťte testy, změřte čas výpočtu (bez generování
   textu, s opakováním) a znovu profilujte. Zapisujte do tabulky:

   | Krok | Změna | Čas `count_words` | Co je teď nahoře v profilu |
   |------|-------|-------------------|----------------------------|
   | 0 | původní verze | | |
   | 1 | … | | |

4. Skončete, až bude `count_words` zanedbatelná proti `make_text`.

Vhodné nástroje: slovník (`dict`), metoda `dict.get`, případně
`collections.Counter`. Pokud použijete `Counter`, ověřte testem, že
pořadí slov se stejným počtem výskytů zůstalo stejné.

### Procvičuje

- testy jako pojistku optimalizace a původní verzi jako orákulum,
- cyklus změna → testy → měření → profil,
- volbu vhodné datové struktury místo lineárního hledání.

---

## Úloha 4 — Kvadratický algoritmus na lineární ★★

Vraťte se k `duplicates.py` a ke svým měřením z domácí přípravy.

1. Do `duplicates.py` doplňte funkci `has_duplicates_fast(values)` se
   stejným docstringem, která se obejde bez dvojitého cyklu. (Nápověda:
   co dělá s duplicitami `set`?)
2. Napište `test_duplicates.py` s parametrizovanými případy, které se
   spustí **na obou** funkcích: prázdný seznam, jeden prvek, žádná
   duplicita, duplicita na začátku, na konci, dvě stejné hodnoty daleko
   od sebe, více duplicit, záporná čísla a řetězce.
3. Rozšiřte `measure_duplicates.py`: pomalou verzi měřte pro 500 až
   4 000 hodnot, rychlou pro 1 000 až 1 000 000 hodnot (vždy
   zdvojnásobujte nebo zdesetinásobte). Ke každé řadě vypište poměry
   mezi velikostmi.
4. Do `odpovedi.md` zapište, jak roste čas každé verze, a porovnejte
   svůj odhad pro 100 000 hodnot z domácí přípravy s rychlou verzí.
5. Zavolejte obě funkce na `[[1, 2], [3], [1, 2]]`. Co se stane a proč?
   Jaký předpoklad o vstupu rychlá verze přidala? Zapište ho do jejího
   docstringu.

### Procvičuje

- měření růstu času na řadě velikostí vstupu,
- záměnu lineárního hledání za množinu,
- uvědomění, že rychlejší varianta může mít jiné předpoklady o vstupu.

---

## Úloha 5 — Profilujte svůj starší program ★★★

Vyberte si jeden ze svých programů z dřívějších cvičení, který zpracovává
data, například ze cvičení
[Práce se soubory](../../07-file-handling-and-file-io/lab/assignment.md)
nebo [Ukládání a serializace dat](../../09-data-storage-and-serialization/lab/assignment.md).

1. Napište si generátor většího vstupu (s pevným seedem), aby program
   běžel alespoň sekundu. Zkuste několik velikostí: desetkrát, stokrát
   větší než původní data.
2. Změřte zvlášť načtení dat, výpočet a zápis výsledku. Ke každé části
   změřte `perf_counter` i `process_time`. Je program spíš
   **CPU-bound**, nebo **I/O-bound**?
3. Profilujte ho a najděte největší položku. Je to váš kód, nebo
   knihovna (`csv`, `json`)?
4. Rozhodněte, zda je optimalizace potřeba. Pokud ano, napište nejdřív
   test, který zajistí stejný výstup, a teprve pak program upravte.
   Pokud ne, zdůvodněte proč.

Zapište si, zda vás výsledek překvapil: je úzké hrdlo tam, kde jste ho
čekali?

### Procvičuje

- volbu reprezentativního scénáře a velikosti vstupu,
- rozlišení wall time a CPU time na vlastním programu,
- rozhodnutí, kdy optimalizace nemá smysl.

---

## Úloha 6 — Optimalizace od AI pod kontrolou ★★★★

Uložte jako `moving_average.py`:

```python
def moving_average(values: list[float], window: int) -> list[float]:
    """Return averages of all consecutive windows of the given length.

    Example: moving_average([1, 2, 3, 4], 2) returns [1.5, 2.5, 3.5].
    If window is longer than the list, return an empty list.
    Raises ValueError if window is smaller than 1.
    """
    if window < 1:
        raise ValueError("window must be at least 1")
    result = []
    for i in range(len(values) - window + 1):
        result.append(sum(values[i:i + window]) / window)
    return result
```

Funkce je správná, ale pro dlouhá okna pomalá. Postupujte v tomto pořadí:

1. **Testy dřív než AI.** Napište `test_moving_average.py` podle
   docstringu: příklad z docstringu, okno délky 1, okno stejně dlouhé
   jako seznam, okno delší než seznam, prázdný seznam, `window=0`
   a záporné okno, desetinná čísla.
2. **Výchozí měření.** Změřte funkci na 100 000 náhodných hodnotách
   (pevný seed) pro okna 10, 100 a 1 000. Jak závisí čas na délce okna?
3. **Požádejte AI o rychlejší verzi.** Uložte ji jako
   `moving_average_ai.py` a do komentáře na začátek souboru zapište, jak
   zněl váš požadavek. Testy spusťte na obou verzích.
4. **Porovnejte výsledky na velkých datech.** Dávají obě verze na
   100 000 hodnotách **přesně** stejný seznam? Pokud ne, zjistěte, jak
   velký je rozdíl a odkud se bere. Rozhodněte, jaká tolerance je
   přijatelná, a zapište ji do testu pomocí `pytest.approx`.
5. **Změřte AI verzi** stejným postupem jako v kroku 2. Jak teď závisí
   čas na délce okna?
6. **Napište měřicí protokol** `protokol.md` podle vzoru z
   [části 10 komentovaných příkladů](../seminar/seminar.md#10-jak-zapsat-výsledek-měření):
   otázka, prostředí, vstupy, metrika, počet opakování a agregace,
   výsledky obou verzí, ověření správnosti, dopad na čitelnost. Na konec
   napište jednou větou, zda byste AI verzi do projektu přijali.

Pokud AI navrhne použít knihovnu (například NumPy), je to legitimní
varianta, ale do protokolu ji zapište jako další závislost projektu
a změřte i čas importu.

### Procvičuje

- testy jako zadání, podle kterého se hodnotí cizí (i AI) kód,
- měření závislosti času na dvou parametrech vstupu,
- rozdíly v posledních desetinných místech po změně postupu výpočtu,
- zápis měření tak, aby ho šlo zopakovat a obhájit.

### Bonus

- Změřte modulem `tracemalloc` špičkovou spotřebu paměti obou verzí
  `moving_average` a zahrňte ji do protokolu.
- Nainstalujte do virtuálního prostředí nástroj
  [`snakeviz`](https://jiffyclub.github.io/snakeviz/) a zobrazte si profil
  `word_stats.prof` jako graf (`snakeviz word_stats.prof`). Jak v něm
  poznáte volací strom, který tabulka neukazuje?

Měřicí protokol z úlohy 6 je přesně ten druh důkazu, který podle
[pravidel předmětu](../../../RULES.md) ukazujete na prezentaci:
co AI navrhla, jak jste to ověřili a čím jste to změřili.
