# Poznámky z AI review

Reálné incidenty z tohoto projektu: co se pokazilo, jak jsem na to přišel a co jsem si z toho odnesl.

| # | Co se stalo | Jak jsem to zachytil | Pravidlo |
|---|---|---|---|
| 1 | Vložil jsem útržky kódu (`// ...`) → zbloudilé `pm.expect(days, ...)` na nejvyšší úrovni skriptu → `ReferenceError`. Runner hlásil „No tests found“ a 31 Errors. | Souhrn Runneru (Errors ≠ Failed) a konzole | Chtít celé soubory, ne útržky. Chyba skriptu není neúspěšný test a může zastavit iteraci. |
| 2 | Tvrzení AI „hodnoty z CSV jsou vždy řetězce“ bylo nepravdivé, Postman převádí čísla a booleany na jejich typy. `=== "true"` udělalo z řádků s `true` hodnotu `false` (5 falešných selhání). | `console.log` dat iterace | Předpoklady ověřit v logu. Vstup normalizovat a přidat kontrolní (guard) test, který selže hlasitě. |
| 3 | Vágní pokyn „doplň `evidence` obdobně“ → `evidence is not defined` ve všech 31 GET testech: 42 červených = 11 skutečných + 31 chyb testu. | Selhání neměla štítek `[BUG-n]` a hlásila `ReferenceError` | Červené testy třídit: štítek = známá vada, `ReferenceError`/`TypeError` = chyba testu, Errors = požadavek nebo prostředí. |
| 4 | Řetěz V2 čte dny z odpovědi API, takže zůstane zelený, i když API zapíše špatný den. | Předpovědí výsledku pro `2028-05-08 → ["2028-08-05"]` a ručním pokusem (sondou) | Očekávání musí být nezávislé na odpovědi: spočítat je ze vstupů požadavku (oracle). |
| 5 | U asserce s oraclem bylo nutné dokázat, že umí selhat. Sabotážní řádek `expected.pop()` jsem nejdřív umístil mimo testovací funkci → `ReferenceError`, test se nezaregistroval. | Runner ukázal „All tests 1“, Errors 1 | Test, který se nezaregistruje, nemůže selhat. Kontrolovat počty testů a po odstranění sabotáže spustit znovu. |
| 6 | Hlášení vad psaná s AI obsahovala vymyšlené nebo parafrázované hlášky a směšovala osoby a data. | Porovnání se surovými logy z konzole (skript) | Jen doslovné citáty. Tabulka důkazů. Neznámé hodnoty označit `[OVĚŘIT]`. *(Pozn.: ověřit v git historii původní znění.)* |
| 7 | Můj mentor špatně přečetl screenshot („dni“ vs. „dní“). Surový log říkal „dní“. | Export surového logu | Ověřovat proti surovým datům, ne proti obrázkům, a to i u tvrzení od AI. |
| 8 | Vestavěné „opravy“ v Postmanu mohou skrýt příznak. | Přijato až ve chvíli, kdy se shodly dva nezávislé signály (`Invalid protocol: get https:` + konzole ukazující `GET get https://…` → zbloudilé `GET ` v poli URL) | Opravu přijmout jen tehdy, když je potvrzená skutečná příčina. |
| 9 | Citát ze specifikace byl upraven, aby seděl na můj výklad. | Porovnání hlášení mezi sebou | Specifikaci citovat doslova. Výklad držet zvlášť a označit `[OVĚŘIT SPEC]`. |
