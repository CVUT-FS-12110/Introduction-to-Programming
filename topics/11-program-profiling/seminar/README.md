# Komentované příklady: analýza výstupů programu (profiling)

[Komentovaný průchod](seminar.md) začíná u programu, který „je nějak
pomalý“, a končí u měřitelně rychlejší verze se stejným výstupem.
Postupně se měří části programu, opakovaně se měří pomocí `timeit`,
čte se profil z `cProfile`, opravuje se úzké hrdlo pod ochranou testů
a sleduje se, jak čas roste se vstupem, kdy program čeká místo počítání
a kolik spotřebuje paměti.

Kód ze společného průchodu je ve složce [`sample_work/`](sample_work/).
`report_slow.py` je výchozí stav, `report.py` konečný; testy v
`test_report.py` ověřují, že obě verze dávají stejný výsledek
(`python -m pytest`). Data vytvoří `python generate_data.py`.
