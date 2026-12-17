# Bug Report: Záměna dne a měsíce

**Název:** POST /Vacation: Požadavek na 2028-05-08 zapíše den 2028-08-05 (vypadá jako záměna dne a měsíce).  
**Prostředí:** tréninkové API, adresa není v repozitáři uvedena (`{{baseUrl}}`). Ověřený běh: 20. 10. 2026.  
**Závažnost:** Vysoká (do kalendáře se zapíše jiný den, než byl zadán).  
**Dle zadání úlohy (parafráze):** Po zaslání id osoby a dat od–do se do kalendáře zapíšou dny dovolené s vynecháním víkendů a svátků (český kalendář; kalendář je omezen na roky 2026–2028). Dotaz na datum vrací datum, den v týdnu a příznak, zda je den dovolená. Samostatná specifikace API neexistuje.  
**Očekávaný výsledek:** 8. 5. 2028 je svátek (Den vítězství, § 1 zákona č. 245/2000 Sb.), proto se nezapíše. Nezapíše se ani žádný jiný den, protože se zapisují jen dny z požadovaného intervalu. `GET /VacationCheck` vrací pro 2028-05-08 i pro 2028-08-05 `IsVacation: false`. Odpověď POST zadání nepopisuje; u správně vynechaných dní vrací API HTTP 200, `MarkedDays = []` a zprávu „Žádné nové dny dovolené (vše již zapsáno nebo jen víkendy/svátky).“  
**Skutečný výsledek:** API vrací HTTP 200, `MarkedDays = ["2028-08-05"]` a zprávu „Zapsáno 1 dní dovolené…“. `GET /VacationCheck` pro 2028-08-05 vrací `IsVacation: true` a `DayOfWeekCz: "So"` (sobota), pro požadovaný 2028-05-08 vrací `IsVacation: false`.  
**Pozorování a výklad:** `[POZOROVÁNO]` V regresním běhu z 19. 10. 2026 je 2028-05-08 jediné datum, které se zapsalo pod jiným datem. Ostatní testovaná data s dnem do 12 (např. 2028-03-07, 2028-05-09, 2028-07-05) se zapsala beze změny a stejné datum v roce 2027 (2027-05-08, sobota) API vynechalo. `[VÝKLAD]` Vzorec odpovídá záměně dne a měsíce, příčinu v API jsem neověřoval.  
**Důkaz:** `evidence/probe_2028-05-08_2026-10-20.md` (primární reprodukce) a řádek `2028-05-08` (`known_bug` = BUG-1) v `evidence/regression_run_2026-10-19.csv`.  

### Kroky pro replikaci
### Primární reprodukce (20. 10. 2026)
**1. POST /Vacation** `{"PersonId": "RP309385", "DateFrom": "2028-05-08", "DateTo": "2028-05-08"}`  
**2. Odpověď POST** `MarkedDays = ["2028-08-05"]`  
**3. Ověřit chybně zapsaný den** `GET /VacationCheck?personId=RP309385&date=2028-08-05` → `IsVacation: true`, `DayOfWeekCz: "So"`  
**4. Ověřit původně požadovaný den** `GET /VacationCheck?personId=RP309385&date=2028-05-08` → `IsVacation: false`, `DayOfWeekCz: "Po"`  

### Sekundární reprodukce (19. 10. 2026)
**1. POST /Vacation** `{"PersonId": "RP745798", "DateFrom": "2028-05-08", "DateTo": "2028-05-08"}`  
**2. Odpověď POST** `MarkedDays = ["2028-08-05"]`  
**3. Ověřit původně požadovaný den** `GET /VacationCheck?personId=RP745798&date=2028-05-08` → `IsVacation: false`  

*Poznámka: Stejné vrácení `MarkedDays = ["2028-08-05"]` zaznamenal i běh z 18. 10. 2026 (osoba `RP870937`); jeho log v repozitáři není.*
