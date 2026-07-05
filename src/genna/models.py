from dataclasses import dataclass
from enum import StrEnum


class Region(StrEnum):
    CN_HAN = "CN-HAN"
    EN_USA = "EN-USA"
    EU_DEU = "EU-DEU"
    EU_SRB = "EU-SRB"
    SU_ARM = "SU-ARM"
    SU_BLR = "SU-BLR"
    SU_JEW = "SU-JEW"
    SU_RUS = "SU-RUS"
    SU_TAT = "SU-TAT"
    SU_UKR = "SU-UKR"


class Locale(StrEnum):
    RU_RU = "ru_RU"
    EN_US = "en_US"
    ZH_CN = "zh_CN"
    SR_RS = "sr_RS"
    DE_DE = "de_DE"
    BE_BY = "be_BY"


class NameType(StrEnum):
    FIRST = "first"
    LAST = "last"
    # TODO Дополнить в будущем.
    # PATRONYMIC = "patronymic"
    # CALLSIGN = "callsign"


class Gender(StrEnum):
    MALE = "m"
    FEMALE = "f"
    ANY = "any"


@dataclass(frozen=True, slots=True)
class NameEntry:
    """
    Запись об имени с переводами на языки.
    """
    region: Region
    name_type: NameType
    gender: Gender
    translations: dict[Locale, str]

    def __post_init__(self) -> None:
        if not self.region:
            raise ValueError("Region cannot be empty.")
        if not self.translations:
            raise ValueError("Translations cannot be empty.")

    @property
    def ru_name(self) -> str | None:
        return self.translations.get(Locale.RU_RU)

    def matches(
            self,
            *,
            region: Region | None = None,
            name_type: NameType | None = None,
            gender: Gender | None = None,
    ) -> bool:
        if region is not None and self.region != region:
            return False
        if name_type is not None and self.name_type != name_type:
            return False
        if gender is not None:
            if self.gender != gender and self.gender != Gender.ANY:
                return False
        return True