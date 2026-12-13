# /AI - Vygenerováno s pomocí AI pro ověření dnů v týdnu z CSV
import datetime
import re
import sys
from pathlib import Path

DEFAULT_CSV = Path("data/regression_table.csv")
DAYS_FULL = ["pondělí", "úterý", "středa", "čtvrtek", "pátek", "sobota", "neděle"]
DAY_PATTERN = re.compile(
    r"(?<!Velký )(?<!Velikonoční )\b(pondělí|úterý|středa|čtvrtek|pátek|sobota|neděle)\b",
    re.IGNORECASE,
)
MOVABLE_HOLIDAY_DAYS = {
    "velký pátek": "pátek",
    "velikonoční pondělí": "pondělí",
}

def get_expected_day(note: str) -> tuple[str | None, str]:
    match = DAY_PATTERN.search(note)
    if match:
        return match.group(1).lower(), "note"

    note_lower = note.lower()
    for holiday, expected_day in MOVABLE_HOLIDAY_DAYS.items():
        if holiday in note_lower:
            return expected_day, "svátek"

    return None, ""

def main() -> None:
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_CSV
    if not csv_path.exists():
        raise FileNotFoundError(f"Soubor nebyl nalezen: {csv_path.resolve()}")

    print(f"Čtu soubor: {csv_path}\n")

    mismatches = 0
    total = 0

    with csv_path.open(encoding="utf-8-sig") as f:
        lines = [line.rstrip("\r\n") for line in f if line.strip()]

    print(f"{'#':<3} | {'Datum':<10} | {'Den (výpočet)':<13} | {'Shoda s note':<18} | Note")
    print("-" * 82)

    for idx, line in enumerate(lines[1:], start=1):
        parts = line.split(",", 4)
        raw_date = parts[0].strip()
        note = parts[4].strip() if len(parts) > 4 else ""

        total += 1
        parsed_date = datetime.date.fromisoformat(raw_date)
        computed_day = DAYS_FULL[parsed_date.weekday()]

        expected_day, source = get_expected_day(note)
        if expected_day:
            if expected_day == computed_day:
                status = "OK" if source == "note" else "OK (svátek)"
            else:
                status = f"ROZPOR ({expected_day})"
                mismatches += 1
        else:
            status = "- (neuvedeno)"

        print(f"{idx:<3} | {raw_date:<10} | {computed_day:<13} | {status:<18} | {note}")

    print("-" * 82)
    print(f"Celkem řádků: {total} | Počet rozporů oproti note: {mismatches}")

if __name__ == "__main__":
    main()
