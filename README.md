# Vacation API – sada integračních testů (Postman + Chai)

Sada testů a vyšetřování REST API pro evidenci dovolené zaměstnanců
(`POST /Vacation`, `GET /VacationCheck`). Vznikla jako součást mé rekvalifikace
z QA Testera na Integration Test Engineera se zaměřením na
**skriptování testů s pomocí AI a kritickou kontrolu výstupů AI**.


## Hlavní body

- **Datově řízená regresní tabulka** (`data/regression_table.csv`, 31 dat) → 217 testů na běh,
  **21 očekávaných selhání = 3 známé třídy vad**, každá označená `[BUG-n]` ve zprávě aserce.
  Červený test bez štítku znamená regresi nebo chybu testu.
- **Očekávání vychází ze specifikace, ne z pozorovaného výstupu.**
  Známé vady zůstávají červené, v testu se „neopravují“.
- **Dynamická testovací data** generovaná v pre-request skriptu (příštích 5 pracovních dnů, týdny se svátkem se přeskakují).
- **Řetězení požadavků + smyčka**: `POST /Vacation` → `GET /VacationCheck` pro každý vrácený den.
- **Nezávislý oracle** pro řetěz (očekávané dny spočítané ze vstupů požadavku, v UTC)
  a **sabotážní kontrola**, která dokazuje, že aserce umí selhat.
- **Důkazy** exportované ze skutečných běhů (`evidence/`), skriptem porovnané s regresní tabulkou.

## Nálezy (viz `bug-reports/`, koncepty)

| ID | Shrnutí | Důkaz |
|----|---------|-------|
| BUG-1 | `2028-05-08` se uloží jako `2028-08-05` (prohozený den a měsíc), uložený den je sobota | `evidence/probe_2028-05-08_2026-10-20.md` |
| BUG-2 | Svátky připadající na víkend se zapisují jako dovolená (5 z 6 testovaných) | `evidence/regression_run_2026-10-19.csv` |
| BUG-3 | Svátky ve všední den se zapisují jako dovolená (5 z 15 testovaných); např. 5. července se v roce 2027 přeskočí, ale v roce 2028 zapíše | totéž |

## Jak spustit

1. Importujte kolekci Postman `postman/Vacation API - testovací sada.postman_collection.json` a nastavte proměnnou kolekce `baseUrl`.
2. Regrese: Runner → složka *Data-Driven Testing* → datový soubor `data/regression_table.csv` → 31 iterací.
   Očekáváno: 217 testů, 21 neúspěšných (všechny označené `[BUG-n]`).
3. Řetěz a smyčka: Runner → složka *Smyčka H1 → V2* → **1 iterace, bez datového souboru**
   (smyčka funguje jen v Runneru, ne při jednom *Send*).

## Struktura

```
postman-scripts/pre-request/   generování dat (dynamická data, osoba na běh)
postman-scripts/tests/         aserce Chai (DDT, řetěz s oraclem, smyčka)
data/                          regresní tabulka (očekávání podle specifikace)
evidence/                      očištěné výsledky skutečných běhů
bug-reports/                   koncepty hlášení vad
docs/                          poznámky z AI review, kontrolní seznam před zveřejněním
screenshots/                   důkazy k experimentům
```

## Práce s AI

AI jsem používal k návrhu skriptů a hlášení a každý výsledek jsem pak zkontroloval. Chyby, kterých jsme se dopustili AI i já, a jak se je podařilo zachytit, jsou v [`docs/ai-review-notes.md`](docs/ai-review-notes.md).

---

## Testované API

**Testované API**. Jde o školicí API vytvořené pro výuku testerů, podle zadání školení obsahuje záměrné chyby. Adresu služby zde neuvádím a proměnná `baseUrl` je v exportu kolekce prázdná. Písemný souhlas vlastníka se zveřejněním adresy zatím nemám. Chování ověřeno během Runneru 17. 12. 2026: 217 testů, 21 očekávaných selhání. [výstup z posledního běhu](screenshots/Run_17122026.png)

---

## Licence

MIT, viz soubor `LICENSE`.
