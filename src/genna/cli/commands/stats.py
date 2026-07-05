import sys
from pathlib import Path

from ...analyzer import compute_stats
from ...loader import load_csv
from ...models import Locale


def run(args: list[str]) -> int:
    """
    Выполнить команду stats.

    Args:
        args: аргументы командной строки (путь к CSV).

    Returns:
        Exit code (0 = success).
    """
    if len(args) != 1:
        print("Usage: python -m genna stats <csv_path>", file=sys.stderr)
        return 1

    csv_path = Path(args[0])

    try:
        entries, duplicates = load_csv(csv_path)
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    stats = compute_stats(entries, duplicates)

    # Вывод статистики
    print(f"Total entries: {stats.total}")
    print(f"Duplicates merged: {stats.duplicates_merged}")
    print()

    print("By type:")
    for name_type, count in sorted(stats.by_type.items()):
        print(f"  {name_type.value}: {count}")
    print()

    print("By gender:")
    for gender, count in sorted(stats.by_gender.items()):
        print(f"  {gender.value}: {count}")
    print()

    print("By region:")
    for region, count in sorted(stats.by_region.items()):
        print(f"  {region}: {count}")
    print()

    print("Locale coverage:")
    for locale in Locale:
        count = stats.locale_coverage.get(locale, 0)
        percentage = (count / stats.total * 100) if stats.total > 0 else 0
        print(f"  {locale.value}: {count} ({percentage:.1f}%)")

    return 0