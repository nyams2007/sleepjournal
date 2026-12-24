# === Stage 19: Смена статуса ===
# Project: SleepJournal
from enum import Enum


class SleepStatus(Enum):
    DREAMING = "dreaming"
    REM = "rem"
    DEEP = "deep"
    LIGHT = "light"
    AWAKE = "awake"


_TRANSITIONS = {
    "dreaming": {SleepStatus.REM, SleepStatus.LIGHT, SleepStatus.AWAKE},
    "rem": {SleepStatus.REM, SleepStatus.DREAMING, SleepStatus.LIGHT, SleepStatus.AWAKE},
    "deep": {SleepStatus.DEEP, SleepStatus.LIGHT, SleepStatus.AWAKE},
    "light": {SleepStatus.LIGHT, SleepStatus.REM, SleepStatus.DEEP, SleepStatus.AWAKE},
    "awake": {SleepStatus.AWAKE, SleepStatus.LIGHT, SleepStatus.REM, SleepStatus.DEEP},
}


class SleepEvent:
    def __init__(self, timestamp, status, reason=None):
        self.timestamp = timestamp
        self.status = SleepStatus(status)
        self.reason = reason

    def record_transition(self, night, to_status, reason=None):
        if to_status not in _TRANSITIONS.get(self.status.value, set()):
            raise ValueError(
                f"Недопустимый переход из {self.status.value} в {to_status.value}"
            )
        self.status = SleepStatus(to_status)
        self.reason = reason
        night.append(self)
        return self

    def to_dict(self):
        return {
            "timestamp": self.timestamp,
            "status": self.status.value,
            "reason": self.reason,
        }
