# Vacation API – sada integračních testů (Postman + Chai)

Sada testů a vyšetřování REST API pro evidenci dovolené zaměstnanců
(`POST /Vacation`, `GET /VacationCheck`). Vznikla jako součást mé rekvalifikace
z QA Testera na Integration Test Engineera se zaměřením na
**skriptování testů s pomocí AI a kritickou kontrolu výstupů AI**.


## Hlavní body

- **Datově řízená regresní tabulka** (`data/regression_table.csv`, 31 dat) → 217 testů na běh,
  **21 očekávaných selhání = 3 známé třídy vad**, každá označená `[BUG-n]` ve zprávě aserce.
  Červený test bez štítku znamená regresi nebo chybu testu.
- **Očekávání vychází ze zadání úlohy, ne z pozorovaného výstupu.**
  Samostatná specifikace API neexistuje, k dispozici je jen slovní zadání (zapsat dovolenou s vynecháním víkendů a svátků, zjistit, zda je den dovolená; kalendář 1. 1. 2026 – 31. 12. 2028). Pojem „spec“ v názvech sloupců a skriptů (např. `post_matches_spec`) znamená toto zadání.
  Známé vady zůstávají červené, v testu se „neopravují“.
- **Dynamická testovací data** generovaná v pre-request skriptu (příštích 5 pracovních dnů, týdny se svátkem se přeskakují).
- **Řetězení požadavků + smyčka**: `POST /Vacation` → `GET /VacationCheck` pro každý vrácený den.
- **Nezávislý oracle** pro řetěz (očekávané dny spočítané ze vstupů požadavku, v UTC)
  a **sabotážní kontrola**, která dokazuje, že aserce umí selhat.
- **Důkazy** exportované ze skutečných běhů (`evidence/`).
- **Plánováno:** Doplnění hraničních hodnot kalendáře (`2026-01-01` a `2028-12-31`), zápisu do minulosti a velkých rozsahů dní, které zatím v `regression_table.csv` chybí (`[OTÁZKA NA ANALYTIKA]`: očekávané chování API mimo podporovaný rozsah dat).

## Nálezy (viz `bug-reports/`)

| ID | Shrnutí | Důkaz |
|----|---------|-------|
| BUG-1 | `2028-05-08` se uloží jako `2028-08-05` (prohozený den a měsíc), uložený den je sobota | `evidence/probe_2028-05-08_2026-10-20.md` |
| BUG-2 | Svátky připadající na víkend se zapisují jako dovolená (5 z 6 testovaných) | `evidence/regression_run_2026-10-19.csv` |
| BUG-3 | Svátky ve všední den se zapisují jako dovolená (5 z 15 testovaných, +1 případ pod BUG-1); např. 5. července se v roce 2027 přeskočí, ale v roce 2028 zapíše | `evidence/regression_run_2026-10-19.csv` |

## Jak spustit

1. Importujte kolekci Postman `postman/Vacation API - testovací sada.postman_collection.json` a nastavte proměnnou kolekce `baseUrl`.
2. Regrese: Runner → složka *Data-Driven Testing* → datový soubor `data/regression_table.csv` → 31 iterací.
   Očekáváno: 217 testů, 21 neúspěšných (všechny označené `[BUG-n]`).
3. Řetěz a smyčka: Runner → složka *Smyčka H1 → V2* → **1 iterace, bez datového souboru**
   (smyčka funguje jen v Runneru, ne při jednom *Send*).
4. Hlídač (případová studie): importujte `postman/Vacation_Calendar_Monitor_DDT.postman_collection.json`, nastavte `baseUrl` a `personId` (pro každý běh novou osobu), Runner → datový soubor `data/svatky_data_monitor_DDT.csv` → 40 iterací.
   Očekáváno na čisté osobě: 200 testů, 17 červených.

## Struktura

```
postman/                       hlavní kolekce Postman a cvičná kopie s hlídačem (případová studie)
postman-scripts/pre-request/   generování dat (dynamická data, osoba na běh)
postman-scripts/tests/         aserce Chai (DDT, řetěz s oraclem, smyčka)
data/                          regresní tabulka (očekávání podle zadání úlohy), data pro hlídače
evidence/                      očištěné výsledky skutečných běhů
bug-reports/                   finální hlášení vad (BUG-1 až BUG-3)
docs/                          klasifikace svátků (holiday-classification.md), poznámky z AI review,
                               případová studie (postman-silent-failure-unresolved-variable.md)
screenshots/                   důkazy k experimentům
weekdays.py                    pomocný Python skript pro ověření dnů v týdnu v CSV
```

## Práce s AI

AI jsem používal k návrhu skriptů a hlášení a každý výsledek jsem pak zkontroloval. Chyby, kterých jsme se dopustili AI i já, a jak se je podařilo zachytit, jsou v [`docs/ai-review-notes.md`](docs/ai-review-notes.md).

## Případová studie: falešně zelené testy v Postmanu

Kromě samotných testovacích kolekcí zde sdílím konkrétní technické situace z testování REST API, jejich analýzu a řešení:

* [Skrytá past v podobě case-sensitivity proměnných a stavovosti dat v Postmanovi](docs/postman-silent-failure-unresolved-variable.md): pokusy na tréninkovém Vacation API (14. 11. 2026) proběhly na cvičné kopii kolekce (její export je v `postman/`).
  * **Problém:** Překlep ve velikosti písmen (`{{PersonId}}` vs. `personId`) způsobil odeslání doslovného textu proměnné. Nevalidovaný vstup a (podle mé hypotézy) stav databáze s již dříve zapsanými dny vedly k falešně zelenému výsledku celého DDT běhu (160 zelených, 0 červených místo 17 červených pro 17 chybně zapsaných svátků).
  * **Řešení a ověření:** Zavedení pravidla izolace testovacích dat (nová entita pro každý běh) a implementace „fail-safe“ hlídače v JavaScriptu (Pre-request + Post-response), jehož funkci jsem ověřil sabotáží vstupů a vypnutím skriptu. Součástí je také formulace dotazu na systémového analytika ohledně validace vstupů (`200 OK` vs. `4xx`).

## Testované API

Jde o školicí API vytvořené pro výuku testerů; podle zadání úlohy obsahuje záměrné chyby. Adresu služby zde neuvádím a proměnná `baseUrl` je v exportech kolekcí prázdná. Písemný souhlas vlastníka se zveřejněním adresy zatím nemám. Chování ověřeno během Runneru 17. 12. 2026: 217 testů, 21 očekávaných selhání. [výstup z posledního běhu](screenshots/Run_17122026.png)

## Licence

MIT, viz soubor `LICENSE`.
