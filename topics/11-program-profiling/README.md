# Analýza výstupů programu (profiling)

Profilování pomáhá zjistit, kde program skutečně tráví čas a spotřebovává
prostředky. Místo odhadů používá měření a vede k cíleným úpravám kódu.

## Prerekvizity

- Funkce a práce s moduly
  ([Funkce](../05-functions-definition-invocation-and-scope/README.md)).
- Základní práce se soubory a kolekcemi
  ([Práce se soubory](../07-file-handling-and-file-io/README.md),
  [Ukládání a serializace dat](../09-data-storage-and-serialization/README.md)).
- Automatické testy a ověřování správnosti programu
  ([Základní principy testování](../10-testing-fundamentals/README.md)).

## Cíle

- Rozlišit měření času, benchmark a profilování.
- Měřit malé úseky kódu pomocí `timeit`.
- Najít nákladné funkce pomocí `cProfile` a číst statistiky `pstats`.
- Rozpoznat úzké hrdlo a navrhnout měřitelnou optimalizaci.
- Porovnávat varianty korektně a zachovat správnost programu.

## Klíčová slova

wall time, CPU time, `perf_counter`, `timeit`, `cProfile`, `pstats`,
`ncalls`, `tottime`, `cumtime`, úzké hrdlo, růst času se vstupem,
`tracemalloc`, měřicí protokol

## Přednáška

- [Slajdy: Analýza výstupů programu (profiling)](lecture/presentation.pdf)

Proč program působí pomalu, jak připravit korektní měření, jak číst
profil a jak optimalizovat tak, aby program zůstal správný.

- [Komentované příklady: profilování](seminar/seminar.md)

Kód ze společného průchodu je ve složce `seminar/sample_work/`.

### Osnova

1. Program, který „je nějak pomalý“: otázka, metrika, požadavek
2. Hrubé měření částí programu (`perf_counter`)
3. Opakované měření a mikrobenchmarky (`timeit`)
4. Profil: `cProfile`, `pstats`, `ncalls`, `tottime`, `cumtime`
5. Testy před optimalizací, původní verze jako orákulum
6. Přesun úzkého hrdla a kdy přestat
7. Jak čas roste s velikostí vstupu
8. Wall time a CPU time
9. Špičková spotřeba paměti (`tracemalloc`)
10. Měřicí protokol

## Domácí příprava

[Zadání domácí přípravy: první měření a první profil](prework/assignment.md)

## Cvičení

[Zadání cvičení](lab/assignment.md)

Příklad: opakované měření a výpis profilu

```python
from pstats import Stats
from timeit import repeat

times = repeat(lambda: build_report(rows), number=1, repeat=5)
print(f"best of 5: {min(times):.3f} s")

# python -m cProfile -o profile.prof report.py
Stats("profile.prof").strip_dirs().sort_stats("cumulative").print_stats(10)
```

## Zdroje

- [Python: `timeit`](https://docs.python.org/3/library/timeit.html)
- [Python: The Python Profilers](https://docs.python.org/3/library/profile.html)
- [Python: `pstats`](https://docs.python.org/3/library/profile.html#module-pstats)
- [Python: `tracemalloc`](https://docs.python.org/3/library/tracemalloc.html)
- [Python: `time.perf_counter` a `time.process_time`](https://docs.python.org/3/library/time.html#time.perf_counter)
