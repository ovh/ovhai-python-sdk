from enum import Enum


class TokenSpecRole(str, Enum):
    ADMINISTRATOR = "administrator"
    AI_TRAINING_OPERATOR = "ai_training_operator"
    AI_TRAINING_READ = "ai_training_read"
    QUANTUM_OPERATOR = "quantum_operator"
    QUANTUM_READER = "quantum_reader"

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
