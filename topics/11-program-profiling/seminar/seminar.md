# Komentované příklady: analýza výstupů programu (profiling)

Minule jste v [části 8 komentovaných příkladů k testování](../../10-testing-fundamentals/seminar/seminar.md#8-měření-času)
změřili `time.perf_counter()` celý běh funkce a napsali test s časovým
limitem. Takové měření řekne, **že** je program pomalý. Dnes zjistíme,
**kde** se čas spotřebuje, a program zrychlíme tak, aby dával pořád
stejný výsledek.

Celý průchod se drží jednoho programu: zpracování dat z teplotních
senzorů. Kód je ve složce [`sample_work/`](sample_work/):

| Soubor | Co obsahuje |
|--------|-------------|
| `generate_data.py` | generátor testovacích měření (pevný seed, pokaždé stejná data) |
| `report_slow.py` | výchozí, pomalá verze programu |
| `report.py` | konečná verze po dvou optimalizacích |
| `test_report.py` | testy, že obě verze dávají stejný výsledek |
| `show_profile.py` | výpis uloženého profilu pomocí `pstats` |
| `string_building.py`, `bench.py`, `cpu_vs_wall.py`, `memory_demo.py` | měřicí skripty k částem 3, 7, 8 a 9 |

Pracujte ve vlastní složce: zkopírujte do ní ze `sample_work` všechny
soubory `.py` kromě `report.py` (ten si vytvoříte v části 5) a všechny
příkazy spouštějte v ní. Čísla v textu jsou z jednoho notebooku
(Python 3.13, Windows). U vás budou jiná; porovnávejte **poměry**
a **pořadí**, ne absolutní hodnoty.

## Co byste měli po společném průchodu umět

- formulovat, co přesně měříte a proč, dřív než začnete měřit,
- změřit jednotlivé části programu pomocí `perf_counter` a opakovaným
  měřením odlišit skutečný rozdíl od šumu,
- použít `timeit` a posoudit, zda zrychlení malého úseku něco znamená
  pro celý program,
- spustit program přes `cProfile`, uložit profil a číst `ncalls`,
  `tottime` a `cumtime`,
- zajistit testy, že optimalizace nezměnila výsledek,
- poznat, že se úzké hrdlo po opravě přesunulo, a rozhodnout, kdy přestat,
- z měření několika velikostí vstupu odhadnout, jak čas roste,
- rozlišit wall time a CPU time a změřit špičkovou spotřebu paměti,
- zapsat výsledek měření tak, aby ho šlo zopakovat.

---

## 1. Program, který „je nějak pomalý“

Vygenerujte data a spusťte výchozí verzi:

```text
python generate_data.py
python report_slow.py
```

```text
5000 rows from 50 sensors written to measurements.csv
Report for 5000 measurements written to report.txt
```

Program načte CSV s měřeními (`time`, `sensor`, `temperature`), pro každý
senzor spočítá počet měření, průměr a maximum a najde **anomálie**:
měření o více než 10 °C nad průměrem všech měření. Výsledek zapíše do
`report.txt`:

```text
S024: n=92, mean=16.56, max=31.94
S044: n=94, mean=17.92, max=22.21
...
Anomalies: 8
  t=1029 S022 41.60
  ...
```

Výpočet obstarává funkce `build_report` v
[`report_slow.py`](sample_work/report_slow.py):

```python
def build_report(rows: list[dict]) -> str:
    summaries = [sensor_summary(rows, sensor) for sensor in unique_sensors(rows)]
    anomalies = find_anomalies(rows)
    return format_report(summaries, anomalies)
```

Na 5000 řádcích běží program asi sekundu a půl. To působí pomalu, ale
„působí pomalu“ není otázka, na kterou jde odpovědět měřením. Formulujme
ji přesně:

> Program bude zpracovávat denní data: **100 000 měření z 500 senzorů**.
> Report má být hotový **do jedné sekundy**. Splňuje to? Pokud ne,
> která část programu za to může?

Tím máme metriku (wall time celého běhu), reprezentativní vstup
a požadavek, podle kterého poznáme, že jsme hotovi.

Hledat příčinu ale začneme na malých datech: pomalá verze by na
požadovaném vstupu běžela minuty (v části 7 to odhadneme) a každý pokus
by trval příliš dlouho. Na velká data se vrátíme v části 6.

**K diskusi, než cokoli změříme:** Prohlédněte si `report_slow.py`
a tipněte si, která funkce je nejpomalejší. Tipy si zapište; v části 4
je porovnáme s měřením.

---

## 2. Hrubé měření: kolik trvá která část

První krok je obyčejný `perf_counter` kolem dvou velkých částí programu:
načtení dat a výpočtu reportu. Spusťte v interaktivním Pythonu nebo
uložte jako skript:

```python
from time import perf_counter

from report_slow import build_report, load_measurements

start = perf_counter()
rows = load_measurements("measurements.csv")
load_time = perf_counter() - start

start = perf_counter()
report = build_report(rows)
build_time = perf_counter() - start

print(f"load: {load_time:.3f} s, build: {build_time:.3f} s")
```

```text
load: 0.011 s, build: 1.551 s
```

Čtení souboru zabere necelou setinu času. Pokud jste tipovali čtení CSV,
tip padl: **disk ani CSV problém nejsou**, čas se spotřebuje ve výpočtu.

Všimněte si, kde jsou hranice měřeného úseku. `print` je až za měřením:
výpis do terminálu také stojí čas a do měřeného výpočtu nepatří.
Načtení souboru je změřené zvlášť, protože nás zajímá, kterou část
opravovat. Kdybychom se ptali „jak dlouho čeká uživatel“, měřili
bychom naopak celý běh včetně načtení.

---

## 3. Jeden běh klame: opakování a `timeit`

Spusťte skript z části 2 třikrát za sebou. Výsledky `build_report`
z našeho notebooku:

```text
1.705 s
1.580 s
1.688 s
```

Rozdíl mezi běhy je kolem 8 %, přestože výpočet pokaždé dělá přesně
totéž. Výsledek ovlivňuje, co dalšího zrovna počítač dělá, a procesor
navíc mění frekvenci podle zátěže a teploty. Při měření celého programu
bývá první běh pomalejší i proto, že operační systém teprve načítá
Python a soubory z disku do cache. Proto se měření **opakuje**
a z výsledků se bere **minimum** (nejméně rušený běh) nebo **medián**.
Průměr snadno zkreslí jeden odlehlý běh.

Opakování za nás obstará modul `timeit`:

```python
from timeit import repeat

from report_slow import build_report, load_measurements

rows = load_measurements("measurements.csv")  # příprava mimo měření
times = repeat(lambda: build_report(rows), number=1, repeat=5)
print(f"best of 5: {min(times):.3f} s")
```

```text
best of 5: 1.433 s
```

`number` říká, kolikrát se funkce zavolá v jednom měření, `repeat`,
kolik takových měření proběhne. U funkce, která běží sekundu, stačí
`number=1`. U úseku, který trvá mikrosekundy, je potřeba tisíce volání,
jinak by se změřila hlavně nepřesnost hodin.

### Mikrobenchmark: je `+=` pomalé?

Častý tip zní „skládání textu přes `+=` je pomalé, má se používat
`join`“ (`format_report` skládá report právě takto). Ověřte to v
[`string_building.py`](sample_work/string_building.py): obě varianty
složí stejný text z 1000 řádků, nejdřív se zkontroluje, že dávají stejný
výsledek, potom se změří.

```text
python string_building.py
```

```text
 with_plus: 148.8 us per call
 with_join: 9.2 us per call
```

`join` vyšel v tomto měření **šestnáctkrát rychlejší** (u vás bude
poměr jiný). Znamená to, že máme přepsat `format_report`? To
z mikrobenchmarku nezjistíme: změřil skládání 1000 umělých řádků, ne
náš program. Náš report má necelých 60 řádků a nevíme, kolik času
v `format_report` program vůbec tráví. Platí přitom jednoduchá mez:
i kdyby přepis zkrátil `format_report` na nulu, ušetří nejvýš tolik,
kolik ta funkce zabírá. Mikrobenchmark odpovídá na otázku „která
varianta je rychlejší“, ne na otázku „co zdržuje můj program“. Na tu
druhou odpovídá profil v části 4.

Pro rychlé pokusy jde `timeit` spustit i z příkazové řádky:

```text
python -m timeit "sum(range(1000))"
```

---

## 4. Profil: kde se čas skutečně spotřebuje

**Profiler** sleduje během programu každé volání funkce: kolikrát
proběhlo a kolik času v něm program strávil. Nejrychlejší vyzkoušení:

```text
python -m cProfile -s cumulative report_slow.py
```

Pro opakovanou analýzu je lepší profil uložit do souboru a číst ho
zvlášť, třeba s různým řazením:

```text
python -m cProfile -o profile.prof report_slow.py
python show_profile.py profile.prof cumulative
```

[`show_profile.py`](sample_work/show_profile.py) je jen několik řádků
modulu `pstats`:

```python
stats = Stats(path)
stats.strip_dirs()  # shorter file names in the table
stats.sort_stats(sort_key)
stats.print_stats(12)  # only the 12 most important rows
```

Výpis (zkrácený):

```text
         25055942 function calls (25055936 primitive calls) in 8.020 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    7.990    7.990 report_slow.py:79(build_report)
        1    0.005    0.005    7.976    7.976 report_slow.py:56(find_anomalies)
     5000    0.012    0.000    7.971    0.002 report_slow.py:51(overall_mean)
     5050    4.242    0.001    7.956    0.002 {built-in method builtins.sum}
 25005000    3.714    0.000    3.714    0.000 report_slow.py:53(<genexpr>)
        1    0.007    0.007    0.026    0.026 report_slow.py:16(load_measurements)
       50    0.011    0.000    0.011    0.000 report_slow.py:40(sensor_summary)
```

Čtěte ho po řádcích shora:

- `build_report` má `cumtime` 7,99 s: v něm a ve všem, co volá, uběhl
  téměř celý běh. To je očekávané, je to hlavní funkce.
- `find_anomalies` má `tottime` 0,005 s, ale `cumtime` 7,98 s. Ve
  **vlastním těle** nedělá skoro nic; čas spotřebují funkce, které volá.
- `overall_mean` byla zavolána **5000krát**. Průměr všech měření je
  jedno číslo, stačilo by ho spočítat jednou. Program ho počítá znovu pro
  každý řádek.
- `<genexpr>` (generátorový výraz uvnitř `sum`) proběhl 25 005 000krát:
  5000 volání × 5001 kroků generátoru. Každý krok je levný, dohromady
  je to téměř polovina času; zbytek připadá na `sum`, který generátor
  pohání. Dvojice `sum` + generátor tedy spotřebuje prakticky celý běh.
- `sum` má 5050 volání: 5000 z `overall_mean` a 50 ze `sensor_summary`
  (jedno pro každý senzor). Jedna funkce může být volána z více míst;
  řádek profilu je součet za všechna.
- `load_measurements` (čtení CSV) a `sensor_summary` jsou v řádu setin
  sekundy.
- `format_report` se mezi nejdražšími položkami vůbec neobjeví. Přepis
  na `join` z části 3 by tedy běh měřitelně nezrychlil.

Řazení podle `cumulative` ukazuje **cestu** k drahému místu, řazení
podle `tottime` (`python show_profile.py profile.prof tottime`) ukazuje,
**kde přímo** se čas tráví. Kdo volá `overall_mean`, vypíše:

```python
from pstats import Stats

Stats("profile.prof").strip_dirs().print_callers("overall_mean")
```

```text
report_slow.py:51(overall_mean)  <-    5000    0.012    7.971  report_slow.py:56(find_anomalies)
```

Problém je tedy v jediném řádku:

```python
for row in rows:
    if row["temperature"] > overall_mean(rows) + ANOMALY_THRESHOLD:
```

**Všimněte si celkového času:** pod profilerem trval běh 8,0 s, bez něj
1,4 s (`timeit` v části 3). Profiler měří každé volání a tím program
zpomaluje, nejvíc tam, kde je hodně malých volání (náš generátor). Profil proto používáme ke
zjištění **rozdělení** času mezi funkce. Na porovnání rychlosti dvou
verzí slouží měření bez profileru (část 3). Kolikrát profiler program
zpomalí, se liší i mezi verzemi Pythonu; podstatné je jen, že zpomaluje.

**K diskusi:** Porovnejte své tipy z části 1 s profilem. Proč je těžké
najít úzké hrdlo čtením kódu? (Volání `overall_mean(rows)` vypadá jako
jeden levný řádek; že uvnitř prochází celý seznam a že běží v cyklu, není
na první pohled vidět.)

---

## 5. Nejdřív testy, pak změna

Než do kódu sáhneme, zajistíme si, že poznáme, kdyby optimalizace změnila
výsledek. Rychlý a špatný program je horší než pomalý a správný.
Ve `sample_work/` je `report.py` už v konečném stavu. Ve své složce si
proto `report.py` vytvořte jako kopii `report_slow.py`:

```text
copy report_slow.py report.py     # Windows
cp report_slow.py report.py       # Linux, macOS
```

V `report.py` budeme dělat změny, `report_slow.py` zůstane beze změny pro
porovnání. [`test_report.py`](sample_work/test_report.py) obsahuje tři
druhy testů:

```python
@pytest.mark.parametrize("module", [report_slow, report])
def test_report_on_hand_made_data(module, small_rows):
    expected = (
        "S002: n=2, mean=21.00, max=22.00\n"
        "S001: n=2, mean=21.00, max=32.00\n"
        "S003: n=1, mean=21.00, max=21.00\n"
        "Anomalies: 1\n"
        "  t=3 S001 32.00\n"
    )
    assert module.build_report(small_rows) == expected
```

1. **Ručně spočítaný malý případ** (pět řádků, průměr 21, mez anomálie
   31). Očekávaný text je odvozený ze zadání, ne ze spuštění programu,
   přesně jako minule.
2. **Hraniční případ:** hodnota přesně na mezi anomálií není anomálie
   (zadání říká „o více než“).
3. **Porovnání s původní verzí** na 2000 vygenerovaných řádcích. Původní
   pomalý program tu slouží jako **testovací orákulum**: víme, že počítá
   správně, a nová verze musí dát přesně stejný text.

Parametrizace přes `module` spouští první dva testy na obou verzích.
Pokud ruční případ selže i na pomalé verzi, je špatně test, ne
optimalizace.

Spusťte je:

```text
python -m pytest -v
```

Na nezměněné kopii musí všechny testy projít. Teprve pak začneme měnit.

Teď oprava. Mez anomálie spočítáme jednou, před cyklem:

```python
def find_anomalies(rows: list[dict]) -> list[dict]:
    """Return measurements more than ANOMALY_THRESHOLD above the overall mean."""
    limit = overall_mean(rows) + ANOMALY_THRESHOLD  # computed once
    anomalies = []
    for row in rows:
        if row["temperature"] > limit:
            anomalies.append(row)
    return anomalies
```

Testy znovu projdou. Nové měření stejným postupem jako v části 3, jen
pro obě verze na stejných datech:

```python
from timeit import repeat

import report
import report_slow

rows = report.load_measurements("measurements.csv")
for module in [report_slow, report]:
    times = repeat(lambda: module.build_report(rows), number=1, repeat=5)
    print(f"{module.__name__ + '.build_report:':<25} {min(times):.3f} s")
```

```text
report_slow.build_report: 1.486 s
report.build_report:      0.013 s
```

Stokrát rychleji jednou změnou. Nejvíc obvykle pomůže odstranit
**zbytečnou práci**, ne psát chytřejší kód.

---

## 6. Úzké hrdlo se přesunulo

Profilujte novou verzi na stejných datech:

```text
python -m cProfile -o profile.prof report.py
python show_profile.py profile.prof tottime
```

```text
         40946 function calls (40940 primitive calls) in 0.042 seconds

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
       50    0.011    0.000    0.011    0.000 report.py:40(sensor_summary)
     5001    0.010    0.000    0.016    0.000 csv.py:174(__next__)
        1    0.006    0.006    0.024    0.024 report.py:16(load_measurements)
        1    0.003    0.003    0.003    0.003 report.py:31(unique_sensors)
```

Nahoře je teď `sensor_summary`, ale celý běh trvá setiny sekundy. Na
5000 řádcích by další optimalizace neměla smysl. Požadavek z části 1
ale mluví o **100 000 měřeních z 500 senzorů**. Vygenerujte taková data
a změřte:

```text
python generate_data.py 100000 big.csv 500
python -m cProfile -o big.prof report.py big.csv
python show_profile.py big.prof tottime
```

```text
         804234 function calls (804228 primitive calls) in 3.579 seconds

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
      500    2.590    0.005    2.597    0.005 report.py:40(sensor_summary)
        1    0.448    0.448    0.448    0.448 report.py:31(unique_sensors)
   100001    0.211    0.000    0.340    0.000 csv.py:174(__next__)
        1    0.130    0.130    0.489    0.489 report.py:16(load_measurements)
```

Celý běh bez profileru změříme tak, že program pětkrát spustíme jako
samostatný proces. Měří se tak i start Pythonu a načtení souboru, tedy
přesně to, na co čeká uživatel:

```python
import subprocess
from time import perf_counter

times = []
for _ in range(5):
    start = perf_counter()
    subprocess.run(
        ["python", "report.py", "big.csv"],  # jako v terminálu
        check=True,
        stdout=subprocess.DEVNULL,  # výpis programu do měření nepatří
    )
    times.append(perf_counter() - start)
print(f"best of 5: {min(times):.3f} s")
```

```text
best of 5: 3.401 s
```

Celý běh trvá 3,4 s: požadavek nesplňujeme a víme proč.
`sensor_summary` se volá pro každý z 500 senzorů a pokaždé projde všech
100 000 řádků, tedy 50 milionů porovnání. Na malých datech s 50 senzory
to nebylo vidět. Druhé místo patří `unique_sensors`: `in` na seznamu
prochází seznam od začátku, pro každý řádek až 500 porovnání.

Tomu se říká **přesun úzkého hrdla**: po odstranění největšího problému
se nahoru dostane další. Zda ho řešit, rozhoduje požadavek, ne profil.

Oprava: projít data **jednou** a hodnoty roztřídit do slovníku podle
senzoru. Klíče slovníku jsou rovnou jednotlivé senzory, takže
`unique_sensors` už nepotřebujeme:

```python
def group_by_sensor(rows: list[dict]) -> dict[str, list[float]]:
    values_by_sensor = {}
    for row in rows:
        sensor = row["sensor"]
        if sensor not in values_by_sensor:
            values_by_sensor[sensor] = []
        values_by_sensor[sensor].append(row["temperature"])
    return values_by_sensor


def sensor_summaries(rows: list[dict]) -> list[dict]:
    summaries = []
    for sensor, values in group_by_sensor(rows).items():
        summaries.append(
            {
                "sensor": sensor,
                "count": len(values),
                "mean": sum(values) / len(values),
                "max": max(values),
            }
        )
    return summaries


def build_report(rows: list[dict]) -> str:
    return format_report(sensor_summaries(rows), find_anomalies(rows))
```

Podmínka `not in` je stejná jako v `unique_sensors`, jen se neptáme
seznamu, ale slovníku. **Seznam** musí prvky projít jeden po druhém,
s 500 senzory až 500 porovnání. **Slovník** si z klíče spočítá *hash*
a podle něj se podívá rovnou na místo, kde klíč má být. Ostatní klíče
neprochází, takže je stejně rychlý při 5 i při 500 senzorech. Totéž se
dá zapsat zkráceně přes `values_by_sensor.setdefault(sensor, []).append(...)`
nebo se slovníkem `defaultdict(list)` z modulu `collections`.

Testy projdou, i když jsme pomocné funkce nahradili jinými: testují
**chování** `build_report` a `find_anomalies`, ne vnitřní pomocné funkce.
Takové testy optimalizaci nebrání, chrání ji.

Celý běh nad velkými daty teď trvá **0,32 s** (z 3,4 s, stejným skriptem,
opět nejlepší z pěti běhů). Profil konečné verze:

```text
         903736 function calls (903730 primitive calls) in 0.573 seconds

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
   100001    0.197    0.000    0.316    0.000 csv.py:174(__next__)
        1    0.120    0.120    0.454    0.454 report.py:23(load_measurements)
        1    0.036    0.036    0.054    0.054 report.py:38(group_by_sensor)
        1    0.003    0.003    0.062    0.062 report.py:52(sensor_summaries)
```

Většinu času teď zabírá čtení a převod CSV. Požadavek je splněný,
**končíme**. `format_report` s `+=` jsme vědomě nechali být: profil
ukázal, že na celek nemá vliv, a přepis by jen přinesl riziko chyby.

Konečný stav je v [`report.py`](sample_work/report.py), výchozí stav
zůstal v `report_slow.py` pro porovnání.

---

## 7. Jak čas roste se vstupem

Kdybychom pomalou verzi zkoušeli jen na 1000 řádcích, trvala by 0,06 s
a nic bychom nepoznali. [`bench.py`](sample_work/bench.py) změří obě
verze `build_report` na několika velikostech vstupu. Data generuje
přímo v paměti, protože otázka zní „jak roste výpočet“, ne „jak rychle se
čte soubor“. Před měřením ověří, že obě verze dávají stejný výsledek.

```text
python bench.py
```

```text
  rows   slow [s]   fast [s]  speedup
  1000     0.0558     0.0003     198x
  2000     0.2433     0.0005     514x  slow x4.4
  4000     0.8623     0.0009     958x  slow x3.5
  8000     3.5342     0.0018    1977x  slow x4.1
```

Při zdvojnásobení vstupu se čas pomalé verze **zhruba zčtyřnásobí**: roste
s druhou mocninou počtu řádků (pro každý z *n* řádků se procházelo všech
*n* řádků). Čas rychlé verze se zhruba zdvojnásobí: roste lineárně.
Zrychlení proto není konstantní: čím větší data, tím víc rozhoduje.

Odhad bez spuštění: pomalá verze na 100 000 řádcích (s 50 senzory jako
v `bench.py`) by trvala zhruba 3,53 s × (100 000 / 8 000)² ≈ 550 s,
tedy asi devět minut.

**Časté chyby:** měřit jedinou, malou velikost vstupu; porovnávat verze
na různých datech (proto pevný seed); porovnávat rychlost dřív, než je
ověřeno, že obě verze počítají totéž.

---

## 8. Wall time a CPU time

Program může být pomalý, i když skoro nic nepočítá: většinu času jen
čeká, třeba na disk nebo síť. [`cpu_vs_wall.py`](sample_work/cpu_vs_wall.py)
změří dvě funkce dvěma hodinami: `perf_counter` (skutečně uplynulý čas,
*wall time*) a `process_time` (čas, kdy procesor prováděl instrukce
našeho procesu, *CPU time*).

```text
python cpu_vs_wall.py
```

```text
 wait_for_device: wall 0.501 s, CPU 0.000 s
         compute: wall 0.320 s, CPU 0.328 s
```

`wait_for_device` simuluje čekání na senzor, disk nebo síť: půl sekundy
uplyne, ale procesor nedělá nic. Takový program je **I/O-bound** a
rychlejší algoritmus mu nepomůže; pomůže méně čekání (dávkové čtení,
méně požadavků, čtení dat jednou místo opakovaně). `compute` je
**CPU-bound**: oba časy jsou prakticky stejné a pomůže méně výpočtů.

Pokud vám program trvá dlouho, ale `process_time` je malý, nehledejte
problém v algoritmu.

Že CPU time vyšel o něco větší než wall time, není chyba: `process_time`
se ve Windows počítá po celých krocích asi 15,6 ms, takže může vyjít
o krok víc nebo míň než skutečnost. U krátkých měření je to znát.

A co čtení našeho CSV? Změřte `load_measurements("big.csv")` oběma
hodinami:

```python
from time import perf_counter, process_time

from report import load_measurements

load_measurements("big.csv")  # první čtení: soubor se načte do cache

wall_start = perf_counter()
cpu_start = process_time()
load_measurements("big.csv")
wall = perf_counter() - wall_start
cpu = process_time() - cpu_start
print(f"load big.csv: wall {wall:.3f} s, CPU {cpu:.3f} s")
```

```text
load big.csv: wall 0.197 s, CPU 0.203 s
```

Oba časy jsou prakticky stejné. I „čtení souboru“ je tu
CPU-bound: soubor je po prvním čtení v cache operačního systému a čas
spotřebuje převod textu na čísla a slovníky, ne disk.

---

## 9. Paměť

Výkon není jen čas. `load_measurements` drží v paměti všechna měření
jako seznam slovníků. [`memory_demo.py`](sample_work/memory_demo.py)
změří modulem `tracemalloc` **špičkovou** spotřebu paměti při výpočtu
průměru dvěma způsoby: z načteného seznamu a průběžně při čtení
souboru, kdy je v paměti vždy jen jeden řádek.

```text
python memory_demo.py big.csv
```

```text
 mean_from_list: mean 20.0555, peak 28.9 MB
 mean_streaming: mean 20.0555, peak 0.1 MB
```

Stejný výsledek a o dva řády méně paměti. (Na některých systémech
vypíše průběžná varianta `0.0 MB`: špička je menší než 0,05 MB.)
Proč tedy `report.py` načítá vše do seznamu? Protože hledání anomálií
potřebuje data projít **dvakrát**: nejdřív spočítat průměr, potom
porovnat každé měření s mezí. Průběžné zpracování by znamenalo číst
a převádět soubor dvakrát; podle části 8 je to práce procesoru, takže by
se čas načítání zhruba zdvojnásobil. Paměť a čas se často vyměňují;
o tom, co je přijatelné, opět rozhoduje požadavek. 29 MB pro denní data
je v pořádku, pro data za rok už by nebylo.

---

## 10. Jak zapsat výsledek měření

Číslo bez podmínek měření je k ničemu. Výsledek optimalizace zapište
tak, aby ho mohl někdo jiný (nebo vy za měsíc) zopakovat:

| Položka | Náš příklad |
|---------|-------------|
| Otázka a požadavek | report pro 100 000 měření z 500 senzorů do 1 s |
| Verze kódu | `report.py` po opravě `find_anomalies` → konečný `report.py` (commit) |
| Prostředí | Python 3.13, Windows, notebook připojený k napájení |
| Vstup | `generate_data.py 100000 big.csv 500`, seed 42 |
| Metrika a způsob měření | wall time celého běhu programu |
| Opakování a agregace | 5 běhů, minimum |
| Výsledek | 3,4 s → 0,32 s (oprava `sensor_summaries`) |
| Správnost | `python -m pytest`: všechny testy prošly, výstup shodný s původní verzí |
| Cena | kód o několik řádků delší (pomocná funkce `group_by_sensor`), čitelnost beze změny; paměť navíc asi 1 MB na pomocný slovník (data sama zabírají 29 MB) |

Přesně tohle se hodí i na prezentaci: ne „AI mi kód zrychlila“, ale
co jste měřili, jak, a čím jste ověřili, že výsledek zůstal správný.

---

## Shrnutí

Pracovní postup, který si odnášíte:

1. Formulujte otázku, metriku a požadavek. „Je to pomalé“ není otázka.
2. Hrubým měřením (`perf_counter`) zjistěte, která velká část program
   zdržuje. Měření opakujte a berte minimum nebo medián.
3. Profilem (`cProfile`, `pstats`) najděte konkrétní funkci. Čtěte
   `ncalls`: nečekaně velký počet volání bývá první stopa.
4. Před změnou mějte testy, nejlépe včetně porovnání s původní verzí.
5. Měňte jednu věc, spusťte testy, změřte znovu a profilujte znovu.
   Úzké hrdlo se přesouvá.
6. Měřte více velikostí vstupu; zdvojnásobení dat odhalí kvadratický
   algoritmus.
7. Skončete, jakmile je požadavek splněný. Mikrooptimalizace mimo úzké
   hrdlo nic nepřinesou.

A k AI: model vám na požádání navrhne „optimalizaci“ bez váhání. Návrh
sám nic nedokazuje: zda je rychlejší, ukáže měření, a zda počítá stejně,
ověří testy. Agent je umí i spustit, ale rozhodnout, co a na jakých
datech měřit a jestli testy hlídají to podstatné, zůstává na vás.
