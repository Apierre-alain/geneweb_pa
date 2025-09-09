"""
Person data model for genealogical records.

This module implements the Person class and related data structures
to represent individuals in genealogical databases, ensuring compatibility
with the OCaml Geneweb implementation.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional

from geneweb.core.sosa import Sosa


class Sex(Enum):
    """Person's biological sex."""

    MALE = "male"
    FEMALE = "female"
    NEUTER = "neuter"


class Access(Enum):
    """Access rights for personal data."""

    PUBLIC = "public"
    PRIVATE = "private"
    SEMI_PUBLIC = "semi_public"
    IF_TITLES = "if_titles"


class Death(Enum):
    """Death status of a person."""

    NOT_DEAD = "not_dead"
    DEAD_YOUNG = "dead_young"
    DEAD_DONT_KNOW_WHEN = "dead_dont_know_when"
    DONT_KNOW_IF_DEAD = "dont_know_if_dead"
    OF_COURSE_DEAD = "of_course_dead"


class Burial(Enum):
    """Burial information."""

    UNKNOWN_BURIAL = "unknown_burial"
    BURIED = "buried"
    CREMATED = "cremated"


class Calendar(Enum):
    """Calendar systems for dates."""

    GREGORIAN = "gregorian"
    JULIAN = "julian"
    FRENCH = "french"
    HEBREW = "hebrew"


@dataclass(eq=True)
class Event:
    """
    Generic event information for genealogical records.

    This class represents any dated event (birth, death, baptism, burial, etc.)
    with associated metadata like place, notes, and sources.

    Attributes:
        date: Date of the event (can be partial, approximate, etc.)
        place: Location where the event occurred
        note: Additional notes about the event
        src: Sources documenting this event
        calendar: Calendar system used for the date
    """

    __date: Optional[datetime] = None
    __raw_date_string: Optional[str] = None
    __place: str = ""
    __note: str = ""
    __src: str = ""
    __calendar: Calendar = Calendar.GREGORIAN

    @property
    def place(self) -> str:
        return self.__place

    @property
    def note(self) -> str:
        return self.__note

    @property
    def src(self) -> str:
        return self.__src

    @property
    def calendar(self) -> Calendar:
        return self.__calendar

    @property
    def date(self) -> Optional[str]:
        if self.__date is not None and isinstance(self.__date, datetime):
            # Convert datetime back to string
            return self.__date.strftime("%Y-%m-%d")
        elif hasattr(self, "__raw_date_string") and self.__raw_date_string is not None:
            # Return original raw string if couldn't be parsed
            return self.__raw_date_string
        else:
            return None

    @property
    def datetime_obj(self) -> Optional[datetime]:
        """Return the internal datetime object if available."""
        return self.__date

    def __init__(
        self,
        date: Optional[datetime] = None,
        place: str = "",
        note: str = "",
        src: str = "",
        calendar: Calendar = Calendar.GREGORIAN,
    ) -> None:

        self.__place = place
        self.__note = note
        self.__src = src
        self.__calendar = calendar
        self.__date = date

    def set_note(self, note: str) -> None:
        self.__note = note

    def set_place(self, place: str) -> None:
        self.__place = place

    def set_date(self, date: Optional[datetime]) -> None:
        self.__date = date

    def set_src(self, src: str) -> None:
        self.__src = src

    def set_calendar(self, calendar: Calendar) -> None:
        self.__calendar = calendar

    def __bool__(self) -> bool:
        """Return True if event has any meaningful data."""
        return bool(self.date or self.place or self.note or self.src)

    def __str__(self) -> str:
        """Return string representation for display."""
        parts = []
        if isinstance(self.date, datetime):
            parts.append(f"Date: {self.date.strftime('%Y-%m-%d')}")
        elif self.date:
            parts.append(f"Date: {self.date}")
        if self.place:
            parts.append(f"Place: {self.place}")
        if self.note:
            parts.append(f"Note: {self.note}")
        return ", ".join(parts) if parts else "No information"


@dataclass(eq=True)
class DeathInfo:
    """
    Death-specific information combining status and event details.

    Attributes:
        status: Death status (alive, dead, unknown, etc.)
        event: Event details for the death (date, place, etc.)
    """

    status: Death = Death.NOT_DEAD
    event: Event = field(default_factory=Event)

    def __bool__(self) -> bool:
        """Return True if death information is meaningful."""
        return self.status != Death.NOT_DEAD or bool(self.event)

    def __str__(self) -> str:
        """Return string representation for display."""
        if self.status == Death.NOT_DEAD and not self.event:
            return "Alive"

        parts = [self.status.value.replace("_", " ").title()]
        if self.event:
            parts.append(str(self.event))
        return " - ".join(parts)


@dataclass(eq=True)
class BurialInfo:
    """
    Burial-specific information combining type and event details.

    Attributes:
        burial_type: Type of burial (buried, cremated, unknown)
        event: Event details for the burial (date, place, etc.)
    """

    burial_type: Burial = Burial.UNKNOWN_BURIAL
    event: Event = field(default_factory=Event)

    def __bool__(self) -> bool:
        """Return True if burial information is meaningful."""
        return self.burial_type != Burial.UNKNOWN_BURIAL or bool(self.event)

    def __str__(self) -> str:
        """Return string representation for display."""
        if self.burial_type == Burial.UNKNOWN_BURIAL and not self.event:
            return "Unknown burial"

        parts = [self.burial_type.value.replace("_", " ").title()]
        if self.event:
            parts.append(str(self.event))
        return " - ".join(parts)


@dataclass(eq=True)
class Person:
    """
    Person data model for genealogical records.

    This class represents an individual in a genealogical database,
    with attributes matching the OCaml Geneweb implementation.

    Attributes:
        first_name: Person's first name (required)
        surname: Person's surname/family name (required)
        occ: Occurrence number for distinguishing homonyms
        sex: Biological sex (required)
        access: Access rights for this person's data
        public_name: Public display name (if different from first_name)
        image: Path/URL to person's image
        occupation: Person's profession or occupation
        birth: Birth information
        baptism: Baptism information
        death: Death status
        burial: Burial type
        notes: General notes about the person
        sources: General sources for person information
        sosa: Sosa genealogical number (optional)
    """

    # Required fields
    first_name: str
    surname: str
    sex: Sex

    # Optional fields with defaults
    occ: int = 0
    access: Access = Access.PUBLIC
    public_name: str = ""
    image: str = ""
    occupation: str = ""

    # Birth information
    birth: Event = field(default_factory=Event)

    # Baptism information
    baptism: Event = field(default_factory=Event)

    # Death information
    death: DeathInfo = field(default_factory=DeathInfo)

    # Burial information
    burial: BurialInfo = field(default_factory=BurialInfo)

    # General information
    notes: str = ""
    sources: str = ""

    # Genealogical information
    sosa: Optional[Sosa] = None

    def __post_init__(self) -> None:
        """Validate person data after initialization."""
        if not self.first_name.strip():
            raise ValueError("First name cannot be empty")

        if not self.surname.strip():
            raise ValueError("Surname cannot be empty")

        if self.occ < 0:
            raise ValueError(f"Occurrence must be non-negative, got {self.occ}")

    def __str__(self) -> str:
        """Return string representation for display."""
        if self.occ > 0:
            return f"{self.first_name} {self.surname} ({self.occ})"
        return f"{self.first_name} {self.surname}"

    def __repr__(self) -> str:
        """Return string representation for debugging."""
        return (
            f"Person(first_name='{self.first_name}', "
            f"surname='{self.surname}', occ={self.occ}, sex={self.sex.name})"
        )

    def __hash__(self) -> int:
        """Return hash value for use in sets and dictionaries."""
        return hash((self.first_name, self.surname, self.occ))

    def __eq__(self, other: object) -> bool:
        """Test equality with another Person."""
        if not isinstance(other, Person):
            return False
        return (
            self.first_name == other.first_name
            and self.surname == other.surname
            and self.occ == other.occ
        )

    def full_name(self) -> str:
        """Return the full name for display."""
        if self.public_name:
            return self.public_name
        return self.__str__()

    def is_alive(self) -> bool:
        """Return True if the person is considered alive."""
        return self.death.status == Death.NOT_DEAD

    def is_dead(self) -> bool:
        """Return True if the person is confirmed dead."""
        return self.death.status in [
            Death.DEAD_YOUNG,
            Death.DEAD_DONT_KNOW_WHEN,
            Death.OF_COURSE_DEAD,
        ]

    def death_status_unknown(self) -> bool:
        """Return True if death status is unknown."""
        return self.death.status == Death.DONT_KNOW_IF_DEAD

    def has_birth_info(self) -> bool:
        """Return True if birth information is available."""
        return bool(self.birth)

    def has_death_info(self) -> bool:
        """Return True if death information is available."""
        return bool(self.death)

    def has_burial_info(self) -> bool:
        """Return True if burial information is available."""
        return bool(self.burial)

    def birth_year(self) -> Optional[str]:
        """Extract birth year from birth date if available."""
        if (
            self.birth
            and self.birth.datetime_obj
            and isinstance(self.birth.datetime_obj, datetime)
        ):
            # If we have a parsed datetime object, use that
            return str(self.birth.datetime_obj.year)
        return None

    def death_year(self) -> Optional[str]:
        """Extract death year from death date if available."""
        if (
            self.death
            and self.death.event
            and self.death.event.datetime_obj
            and isinstance(self.death.event.datetime_obj, datetime)
        ):
            # If we have a parsed datetime object, use that
            return str(self.death.event.datetime_obj.year)
        return None

    def lifespan(self) -> str:
        """Return a formatted lifespan string (birth year - death year)."""
        birth_yr = self.birth_year()
        death_yr = self.death_year()

        if birth_yr and death_yr:
            return f"{birth_yr} - {death_yr}"
        elif birth_yr and self.is_dead():
            return f"{birth_yr} - ?"
        elif birth_yr:
            return f"{birth_yr} - "
        elif death_yr:
            return f"? - {death_yr}"
        else:
            return ""
