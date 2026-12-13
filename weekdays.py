# /AI - Vygenerováno s pomocí AI pro ověření dnů v týdnu z CSV
import datetime
import re
import sys
from pathlib import Path

DEFAULT_CSV = Path("data/regression_table.csv")
DAYS_FULL = ["pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota", "neděle"]
DAY_PATTERN = re.compile(
    r"\b(pondělí|úterý|středa|čtvrtek|pátek|sobota|neděle)\b",
    re.IGNORECASE,
)

def main() -> None:
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_CSV
    if not csv_path.exists():
        raise FileNotFoundError(f"Soubor nebyl nalezen: {csv_path.resolve()}")

    print(f"Čtu soubor: {csv_path}\n")

    mismatches = 0
    total = 0

    with csv_path.open(encoding="utf-8-sig") as f:
        lines = [line.rstrip("\r\n") for line in f if line.strip()]

    print(f"{'#':<3} | {'Datum':<10} | {'Den (výpočet)':<13} | {'Shoda s note':<16} | Note")
    print("-" * 80)

    for idx, line in enumerate(lines[1:], start=1):
        parts = line.split(",", 4)
        raw_date = parts[0].strip()
        note = parts[4].strip() if len(parts) > 4 else ""

        total += 1
        parsed_date = datetime.date.fromisoformat(raw_date)
        computed_day = DAYS_FULL[parsed_date.weekday()]

        match = DAY_PATTERN.search(note)
        if match:
            claimed_day = match.group(1).lower()
            if claimed_day == computed_day:
                status = "OK"
            else:
                status = f"ROZPOR ({claimed_day})"
                mismatches += 1
        else:
            status = "- (neuvedeno)"

        print(f"{idx:<3} | {raw_date:<10} | {computed_day:<13} | {status:<16} | {note}")

    print("-" * 80)
    print(f"Celkem řádků: {total} | Počet rozporů oproti note: {mismatches}")

if __name__ == "__main__":
    main()
