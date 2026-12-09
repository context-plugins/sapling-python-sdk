from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Label2(int, Enum):
    VALUE_0 = 0
    VALUE_1 = 1

    __str__ = str.__str__


Label2OrInt: TypeAlias = Annotated[Label2 | int, open_enum_validator(Label2)]
