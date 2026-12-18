from enum import Enum


class LicensingType(str, Enum):
    PER_APP = "per-app"
    PER_REPLICA = "per-replica"
    PER_RESOURCE = "per-resource"
    PER_SECOND_BRACKET = "per-second-bracket"

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member

    def __str__(self) -> str:
        return str(self.value)
