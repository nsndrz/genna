import csv
import sys
from pathlib import Path

from .models import Region, Gender, Locale, NameEntry, NameType


def load_csv(path: Path) -> tuple[list[NameEntry], int]:
    """
    Загрузить CSV с именами.

    Returns:
        (entries, duplicates_count) — список уникальных записей и количество дубликатов.

    Raises:
        ValueError: если заголовок CSV некорректен.
        FileNotFoundError: если файл не найден.
    """
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {path}")

    entries: list[NameEntry] = []
    seen: set[tuple[Region, NameType, Gender, str | None]] = set()
    duplicates_count = 0
    line_number = 0

    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        # Валидация заголовка
        if reader.fieldnames is None:
            raise ValueError("CSV file is empty or has no header.")

        expected_columns = {"region", "type", "gender"} | {loc.value for loc in Locale}
        actual_columns = set(reader.fieldnames)
        missing = expected_columns - actual_columns
        if missing:
            raise ValueError(f"Missing columns in CSV header: {missing}")

        for line_number, row in enumerate(reader, start=2):  # start=2 (первая строка — заголовок)
            region_str = row["region"].strip().upper()
            type_str = row["type"].strip().lower()
            gender_str = row["gender"].strip().lower()

            try:
                region = Region(region_str)
                name_type = NameType(type_str)
                gender = Gender(gender_str)
            except ValueError as e:
                print(f"Warning: line {line_number}: invalid type/gender: {e}", file=sys.stderr)
                continue

            # Извлечь переводы (только непустые)
            translations: dict[Locale, str] = {}
            for locale in Locale:
                value = row.get(locale.value, "").strip()
                if value:
                    translations[locale] = value

            # Пропуск полностью пустых строк
            if not translations:
                print(f"Warning: line {line_number}: all translations empty, skipping", file=sys.stderr)
                continue

            # Дедупликация по (region, type, gender, ru_RU)
            ru_name = translations.get(Locale.RU_RU)
            dedup_key = (region, name_type, gender, ru_name)

            if dedup_key in seen:
                duplicates_count += 1
                continue

            seen.add(dedup_key)
            entries.append(NameEntry(region=region, name_type=name_type, gender=gender, translations=translations))

    entries.sort(key=lambda e: (e.region, e.name_type, e.gender, e.ru_name or ""))

    return entries, duplicates_count