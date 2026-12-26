# === Stage 20: История изменений ===
# Project: SleepJournal
from datetime import datetime


class NightChange:
    __slots__ = ("field", "value", "changed_at")

    def __init__(self, field, value, changed_at=None):
        self.field = field
        self.value = value
        self.changed_at = changed_at or datetime.now()

    def as_record(self):
        return {"field": self.field, "value": self.value, "changed_at": self.changed_at}


class NightHistory:
    def __init__(self):
        self._changes = []

    def record(self, field, value, changed_at=None):
        self._changes.append(NightChange(field, value, changed_at))
        return self._changes[-1]

    def add(self, changes):
        self._changes.extend(changes)

    def get(self, field):
        for change in reversed(self._changes):
            if change.field == field:
                return change.value
        return None

    def get_at(self, field, when):
        for change in reversed(self._changes):
            if change.field == field and change.changed_at <= when:
                return change.value
        return None

    def since(self, when):
        return [c.as_record() for c in self._changes if c.changed_at >= when]

    def all(self):
        return [c.as_record() for c in self._changes]

    def __len__(self):
        return len(self._changes)

    def __iter__(self):
        return iter(self._changes)
