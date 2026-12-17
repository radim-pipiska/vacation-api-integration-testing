# Bug Report: Svátky o víkendu

**Název:** POST /Vacation: Některé české svátky připadající na sobotu/neděli jsou chybně zapisovány jako dovolená.  
**Prostředí:** tréninkové API, adresa není v repozitáři uvedena (`{{baseUrl}}`). Ověřený běh: 19. 10. 2026.  
**Závažnost:** Střední  
**Dle zadání úlohy (parafráze):** Do kalendáře se zapíšou dny dovolené s vynecháním víkendů a svátků (český kalendář). Samostatná specifikace API neexistuje.  
**Výklad:** `[VÝKLAD]` Očekávání nezávisí na tom, zda se pojem „svátek“ čte široce, nebo úzce: víkendový den se podle zadání vynechává vždy.  
**Popis chyby:** Z 6 testovaných svátků připadajících na víkend (sobotu/neděli) API 5 zapsalo jako dovolenou (`known_bug` = BUG-2) a pouze 1 (2027-05-08) správně vynechalo. Běh z 18. 10. 2026 se shodoval, jeho log v repozitáři není.  
**Očekávaný výsledek:** Víkendový den se nezapíše, ať je svátek, nebo ne: `GET /VacationCheck` vrací `IsVacation: false`. Odpověď POST zadání nepopisuje; u správně vynechaných dní vrací API HTTP 200, `MarkedDays = []` a zprávu „Žádné nové dny dovolené (vše již zapsáno nebo jen víkendy/svátky).“  
**Skutečný výsledek:** HTTP 200, `MarkedDays = ["YYYY-MM-DD"]`, zpráva „Zapsáno 1 dní dovolené…“ a `GET /VacationCheck` vrací `IsVacation: true`.  
**Důkaz:** `evidence/regression_run_2026-10-19.csv` (řádky, kde `known_bug` = BUG-2).  

### Přehled testovaných případů
| Datum | Název svátku | Den v týdnu | PersonId | Skutečný výsledek (MarkedDays) | Stav v GET /VacationCheck |
|---|---|---|---|---|---|
| 2026-12-26 | 2. svátek vánoční | Sobota | RP745798 | ["2026-12-26"] | IsVacation: true |
| 2027-05-01 | Svátek práce | Sobota | RP745798 | ["2027-05-01"] | IsVacation: true |
| 2027-12-25 | 1. svátek vánoční | Sobota | RP745798 | ["2027-12-25"] | IsVacation: true |
| 2027-12-26 | 2. svátek vánoční | Neděle | RP745798 | ["2027-12-26"] | IsVacation: true |
| 2028-10-28 | Den vzniku ČSR | Sobota | RP745798 | ["2028-10-28"] | IsVacation: true |

**Vynecháno / Správné chování pro porovnání:** 2027-05-08 (sobota, Den vítězství): správně vynecháno (`MarkedDays = []`)  
**Běžné víkendové dny (nejsou svátek):** 2026-10-17, 2027-05-15 (sobota): správně vynecháno (`MarkedDays = []`).  

### Kroky pro replikaci (příklad pro 2027-05-01)
**1. Odeslat POST /Vacation** `{"PersonId": "RP745798", "DateFrom": "2027-05-01", "DateTo": "2027-05-01"}`  
**2. Očekávaný výsledek** nic se nezapíše; API u správně vynechaných dní vrací HTTP 200, `MarkedDays = []` a zprávu „Žádné nové dny dovolené (vše již zapsáno nebo jen víkendy/svátky).“  
**3. Skutečný výsledek** HTTP 200, `MarkedDays = ["2027-05-01"]`, zpráva „Zapsáno 1 dní dovolené…“  
**4. Ověřit stav přes GET** `GET /VacationCheck?personId=RP745798&date=2027-05-01` → `IsVacation: true` (očekáváno `false`)
