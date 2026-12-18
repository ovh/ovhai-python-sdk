from enum import Enum


class AutomaticScalingStrategyCustomMetricsFormat(str, Enum):
    JSON = "JSON"
    PROMETHEUS = "PROMETHEUS"
    XML = "XML"
    YAML = "YAML"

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
