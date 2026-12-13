# Klasifikace svátků podle zákona č. 245/2000 Sb.

Přehled všech 31 testovacích dat rozdělený podle [zákona č. 245/2000 Sb., ve znění zákona č. 59/2026 Sb. (účinném od 13. 5. 2026)](https://e-sbirka.gov.cz/sb/2000/245/2026-05-13). [Novela č. 59/2026 Sb.](https://www.zakonyprolidi.cz/cs/2026-59) doplnila pouze významný den v § 4 (30. březen – Den české vlajky); § 1 a § 2 zůstávají beze změny. `[POZOROVÁNO]` 13. 12. 2026 jsem porovnal text § 1 a § 2 v aktuálním znění s tabulkou a našel jsem shodu. Vstupní CSV soubor zůstává beze změny.

## Nesvátky (10)

### Pracovní dny (8)
* `2027-07-30` (pá)
* `2027-09-15` (st)
* `2028-02-29` (út)
* `2028-03-07` (út)
* `2028-04-19` (st)
* `2028-04-26` (st)
* `2028-05-09` (út)
* `2028-05-15` (po)

### Běžné soboty (2)
* `2026-10-17` (so)
* `2027-05-15` (so)

## § 1 Státní svátky (12)

| Datum | Den | knownBug |
| :--- | :--- | :--- |
| `2026-10-28` | st | |
| `2027-05-08` | so | |
| `2027-07-05` | po | |
| `2027-07-06` | út | |
| `2027-09-28` | út | |
| `2027-11-17` | st | |
| `2028-05-08` | po | `BUG-1` |
| `2028-07-05` | st | `BUG-3` |
| `2028-07-06` | čt | `BUG-3` |
| `2028-09-28` | čt | |
| `2028-10-28` | so | `BUG-2` |
| `2028-11-17` | pá | `BUG-3` |

## § 2 Ostatní svátky (9)

| Datum | Den | Svátek | knownBug |
| :--- | :--- | :--- | :--- |
| `2026-12-24` | čt | Štědrý den | |
| `2026-12-26` | so | 2. svátek vánoční | `BUG-2` |
| `2027-03-26` | pá | Velký pátek | `BUG-3` |
| `2027-05-01` | so | Svátek práce | `BUG-2` |
| `2027-12-24` | pá | Štědrý den | |
| `2027-12-25` | so | 1. svátek vánoční | `BUG-2` |
| `2027-12-26` | ne | 2. svátek vánoční | `BUG-2` |
| `2028-04-17` | po | Velikonoční pondělí | `BUG-3` |
| `2028-05-01` | po | Svátek práce | |

## Důsledky pro očekávání testů ([VÝKLAD])

* **Víkendové řádky:** Kategorizace svátku u nich nemění chování; očekávanou nulu jim dává samotný víkend, pokud specifikace víkendy vylučuje (potřeba ověřit doslovným citátem specifikace).
* **Pět všedních dnů pouze v § 2:** `2026-12-24`, `2027-12-24`, `2028-05-01`, `2027-03-26` a `2028-04-17`. Očekávání `0` mají jen při širším čtení „státní svátky = dny pracovního klidu“.
* **Doslovné čtení „státní svátky = § 1“:** Výsledek se mění v obou směrech:
  * `BUG-3` by zůstala jen na třech datech (`2028-07-05`, `2028-07-06`, `2028-11-17`).
  * U Velkého pátku (`2027-03-26`) a Velikonočního pondělí (`2028-04-17`) by API zapisovalo správně.
  * U tří dat, která API přeskočilo a testy je berou jako správná (`2026-12-24`, `2027-12-24`, `2028-05-01`), by byl výsledek opačný. Rozhoduje, zda specifikace přeskočení vyžaduje, či nikoli.

### Poznámka pro veřejnou dokumentaci
Kategorizace `BUG-3` (a související očekávání u svátků podle § 2) závisí na výkladu specifikace, dokud autor specifikace nepotvrdí zamýšlený význam pojmu „státní svátky“.
