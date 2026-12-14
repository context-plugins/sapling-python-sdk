from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeApiV1PiiRequest(str, Enum):
    EMAIL = "email"
    PHONE = "phone"
    SSN = "ssn"
    CREDIT_CARD = "credit_card"
    IP_ADDRESS = "ip_address"
    IBAN = "iban"
    US_BANK_ROUTING = "us_bank_routing"
    PERSON = "person"
    ORGANIZATION = "organization"
    LOCATION = "location"

    __str__ = str.__str__


TypeApiV1PiiRequestOrStr: TypeAlias = Annotated[TypeApiV1PiiRequest | str, open_enum_validator(TypeApiV1PiiRequest)]
