from dataclasses import dataclass, field
from typing import Iterable

from .models import Region, Gender, Locale, NameEntry, NameType


@dataclass
class Stats:
    """Статистика по загруженным именам."""
    total: int
    duplicates_merged: int
    by_type: dict[NameType, int] = field(default_factory=dict)
    by_gender: dict[Gender, int] = field(default_factory=dict)
    by_region: dict[Region, int] = field(default_factory=dict)
    locale_coverage: dict[Locale, int] = field(default_factory=dict)


def compute_stats(entries: list[NameEntry], duplicates_merged: int) -> Stats:
    """
    Вычислить статистику по списку имён.

    Args:
        entries: список уникальных записей.
        duplicates_merged: количество схлопнутых дубликатов.

    Returns:
        Stats с распределениями.
    """
    stats = Stats(
        total=len(entries),
        duplicates_merged=duplicates_merged,
    )

    for entry in entries:
        # По типу
        stats.by_type[entry.name_type] = stats.by_type.get(entry.name_type, 0) + 1

        # По полу
        stats.by_gender[entry.gender] = stats.by_gender.get(entry.gender, 0) + 1

        # По региону
        stats.by_region[entry.region] = stats.by_region.get(entry.region, 0) + 1

        # Покрытие локалей
        for locale in entry.translations:
            stats.locale_coverage[locale] = stats.locale_coverage.get(locale, 0) + 1

    return stats


def filter_entries(
        entries: Iterable[NameEntry],
        *,
        region: Region | None = None,
        name_type: NameType | None = None,
        gender: Gender | None = None,
) -> list[NameEntry]:
    """
    Фильтрация записей по параметрам.

    Все параметры опциональны, комбинируются через AND.
    """
    return [
        entry for entry in entries
        if entry.matches(region=region, name_type=name_type, gender=gender)
    ]