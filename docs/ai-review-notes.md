# Poznámky z AI review

Reálné incidenty z tohoto projektu: co se pokazilo, jak jsem na to přišel a co jsem si z toho odnesl.

| # | Co se stalo | Jak jsem to zachytil | Pravidlo |
|---|---|---|---|
| 1 | Vložil jsem útržky kódu (`// ...`) → osamocený `pm.expect(days, ...)` na nejvyšší úrovni skriptu → `ReferenceError`. Runner hlásil „No tests found“ a 31 Errors. | Souhrn Runneru (Errors ≠ Failed) a konzole | Chtít celé soubory, ne útržky. Chyba skriptu není neúspěšný test a může zastavit iteraci. |
| 2 | Tvrzení AI „hodnoty z CSV jsou vždy řetězce“ bylo nepravdivé, Postman převádí čísla a booleany na jejich typy. `=== "true"` udělalo z řádků s `true` hodnotu `false` (5 falešných selhání). | `console.log` dat iterace | Předpoklady ověřit v logu. Vstup normalizovat a přidat kontrolní (guard) test, který selže hlasitě. |
| 3 | Vágní pokyn „doplň `evidence` obdobně“ → `evidence is not defined` ve všech 31 GET testech: 42 červených = 11 skutečných + 31 chyb testu. | Selhání neměla štítek `[BUG-n]` a hlásila `ReferenceError` | Červené testy třídit: štítek = známá vada, `ReferenceError`/`TypeError` = chyba testu, Errors = požadavek nebo prostředí. |
| 4 | Řetěz V2 čte dny z odpovědi API, takže zůstane zelený, i když API zapíše špatný den. | Předpovědí výsledku pro `2028-05-08 → ["2028-08-05"]` a ručním dotazem (sondou) | Očekávání spočítat nezávisle ze vstupů (oracle). |
| 5 | U aserce s oraclem bylo nutné dokázat, že umí selhat. Záměrně „rozbitý“ řádek `expected.pop()` (sabotáž) jsem nejdřív umístil mimo testovací funkci → `ReferenceError`, test se nezaregistroval. | Runner ukázal „All tests 1“, Errors 1 | Test, který se nezaregistruje, nemůže selhat. Kontrolovat počty testů a po odstranění sabotáže spustit znovu. |
| 6 | Můj mentor špatně přečetl screenshot („dni“ vs. „dní“). Surový log říkal „dní“. | Export surového logu | Ověřovat proti surovým datům, ne proti obrázkům, a to i u tvrzení od AI. |
| 7 | Vestavěné „opravy“ v Postmanu mohou skrýt příznak. | Přijato až ve chvíli, kdy se shodly dva nezávislé signály (`Invalid protocol: get https:` + konzole ukazující `GET get https://…` → zbloudilé `GET ` v poli URL) | Opravu přijmout jen tehdy, když je potvrzená skutečná příčina. |
| 8 | Zadání úlohy bylo při generování konceptů upraveno (AI si domyslela slovo „státní“ u svátků a naformulovala to jako formální specifikaci). | Porovnání hlášení se slovním zadáním úlohy | Znění zadání úlohy nepřikrášlovat a nevydávat ho za formální specifikaci. Vlastní výklad držet zvlášť a nejasnosti označit `[OVĚŘIT ZADÁNÍ]`. |

---

*Poznámka: Částečně překlad s AI (`/AI`), částečně vlastní úpravy.*
