# Bug Report: Svátky ve všední den

**Název:** POST /Vacation: Některé státní a ostatní svátky připadající na všední dny jsou chybně zapisovány jako dovolená.  
**Prostředí:** tréninkové API, adresa není v repozitáři uvedena (`{{baseUrl}}`). Ověřený běh: 19. 10. 2026.  
**Závažnost:** Střední  
**Dle zadání úlohy (parafráze):** Do kalendáře se zapíšou dny dovolené s vynecháním víkendů a svátků (český kalendář). Samostatná specifikace API neexistuje.  
**Výklad:** `[VÝKLAD]` Zadání nerozlišuje státní a ostatní svátky, proto počítám s oběma druhy podle zákona č. 245/2000 Sb. (§ 1 a § 2). Zařazení všech 31 testovaných dat je v `docs/holiday-classification.md`.  
**Popis chyby:** Z 15 testovaných svátků připadajících na všední den (pondělí až pátek) API 9 správně vynechalo, 5 zapsalo jako dovolenou (`known_bug` = BUG-3) a 1 zapsalo na jiný den (2028-05-08, viz BUG-1). Příklad: 5. 7. se v roce 2027 vynechá, v roce 2028 se zapíše. Běh z 18. 10. 2026 se shodoval, jeho log v repozitáři není.  
**Očekávaný výsledek:** Svátek se nezapíše: `GET /VacationCheck` vrací `IsVacation: false`. Odpověď POST zadání nepopisuje; u správně vynechaných dní vrací API HTTP 200, `MarkedDays = []` a zprávu „Žádné nové dny dovolené (vše již zapsáno nebo jen víkendy/svátky).“  
**Skutečný výsledek:** HTTP 200, `MarkedDays = ["YYYY-MM-DD"]`, zpráva „Zapsáno 1 dní dovolené…“ a `GET /VacationCheck` vrací `IsVacation: true`.  
**Důkaz:** `evidence/regression_run_2026-10-19.csv` (řádky, kde `known_bug` = BUG-3).  

### Přehled testovaných případů
| Datum | Název svátku | Den v týdnu | PersonId | Skutečný výsledek (MarkedDays) | Stav v GET /VacationCheck |
|---|---|---|---|---|---|
| 2028-07-05 | Cyril a Metoděj | Středa | RP745798 | ["2028-07-05"] | IsVacation: true |
| 2027-03-26 | Velký pátek | Pátek | RP745798 | ["2027-03-26"] | IsVacation: true |
| 2028-04-17 | Velikonoční pondělí | Pondělí | RP745798 | ["2028-04-17"] | IsVacation: true |
| 2028-07-06 | Den upálení mistra Jana Husa | Čtvrtek | RP745798 | ["2028-07-06"] | IsVacation: true |
| 2028-11-17 | Den boje za svobodu a demokracii | Pátek | RP745798 | ["2028-11-17"] | IsVacation: true |

**Vynecháno / Správné chování pro porovnání:** 2027-07-05 (pondělí, Cyril a Metoděj): správně vynecháno (`MarkedDays = []`)  
**Další dny, kdy bylo správně vynecháno:** 2026-10-28, 2026-12-24, 2027-12-24, 2027-07-06, 2027-09-28, 2027-11-17, 2028-05-01, 2028-09-28.  

### Kroky pro replikaci (příklad pro 2028-07-05)
**1. Odeslat POST /Vacation** `{"PersonId": "RP745798", "DateFrom": "2028-07-05", "DateTo": "2028-07-05"}`  
**2. Očekávaný výsledek** nic se nezapíše; API u správně vynechaných dní vrací HTTP 200, `MarkedDays = []` a zprávu „Žádné nové dny dovolené (vše již zapsáno nebo jen víkendy/svátky).“  
**3. Skutečný výsledek** HTTP 200, `MarkedDays = ["2028-07-05"]`, zpráva „Zapsáno 1 dní dovolené…“  
**4. Ověřit stav přes GET** `GET /VacationCheck?personId=RP745798&date=2028-07-05` → `IsVacation: true` (očekáváno `false`)
