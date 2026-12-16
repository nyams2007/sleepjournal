# === Stage 17: Избранное ===
# Project: SleepJournal
from datetime import date


class Favorite:
    def __init__(self, night, marked):
        self.night = night
        self.marked = marked

    def toggle(self):
        self.marked = not self.marked

    def is_marked(self):
        return self.marked


def mark_favorite(nights, night):
    for favorite in nights.get_favorites():
        if favorite.night is night:
            favorite.toggle()
            return
    nights.add_favorite(Favorite(night, True))


def unmark_favorite(nights, night):
    nights.remove_favorite(night)


def selected_nights(nights):
    return [favorite.night for favorite in nights.get_favorites() if favorite.marked]
