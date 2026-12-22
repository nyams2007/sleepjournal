# === Stage 18: Статусы записей ===
# Project: SleepJournal
import enum


class NightStatus(enum.Enum):
    """Статусы жизненного цикла ночи в журнале сна.

    Ночь проходит путь от ввода данных до финального архивирования.
    Статусы отражают, насколько данные готовы и насколько запись
    «живая» для последующего редактирования.
    """

    DRAFT = "draft"
    """Черновик: данные введены, но ещё не проверены пользователем."""

    VALIDATED = "validated"
    """Данные прошли валидацию и готовы к анализу."""

    ARCHIVED = "archived"
    """Запись завершена и добавлена в недельные выводы."""

    DELETED = "deleted"
    """Запись помечена как удалённая (сохраняет историю изменений)."""


class NightTransition(enum.Enum):
    """Допустимые переходы между статусами ночи.

    Каждая пара (from_status, to_status) описывает единственное
    разрешённое движение в жизненном цикле. Порядок отражает
    естественный прогресс от черновика к архивированию.
    """

    DRAFT_TO_VALIDATED = ("draft", "validated")
    """Черновик → валидирован: пользователь подтвердил корректность."""

    VALIDATED_TO_ARCHIVED = ("validated", "archived")
    """Валидирован → архивирован: ночь добавлена в выводы за неделю."""

    VALIDATED_TO_DRAFT = ("validated", "draft")
    """Валидирован → черновик: возврат для правки до архивации."""

    DELETED_TO_DRAFT = ("deleted", "draft")
    """Удалён → черновик: восстановление записи из истории."""

    ARCHIVED_TO_DRAFT = ("archived", "draft")
    """Архивирован → черновик: извлечение для редактирования."""


def allowed_transitions():
    """Возвращает список допустимых переходов.

    Каждая запись — кортеж (откуда, куда), описывающий допустимое
    движение между статусами жизненного цикла ночи.
    """

    return list(NightTransition)


def is_transition_allowed(from_status, to_status):
    """Проверяет, допустим ли переход от одного статуса к другому.

    Args:
        from_status: текущий статус ночи (NightStatus или строка).
        to_status: целевой статус ночи (NightStatus или строка).

    Returns:
        bool: True, если переход разрешён, иначе False.
    """

    if not isinstance(from_status, str):
        from_status = from_status.value
    if not isinstance(to_status, str):
        to_status = to_status.value

    for transition in allowed_transitions():
        if transition.from_status == from_status and transition.to_status == to_status:
            return True
    return False


def next_status(current_status):
    """Возвращает следующий допустимый статус из текущего (без учёта направления).

    Args:
        current_status: текущий статус ночи (NightStatus или строка).

    Returns:
        NightStatus или None, если текущий статус является конечным.
    """

    if not isinstance(current_status, str):
        current_status = current_status.value

    for transition in allowed_transitions():
        if transition.from_status == current_status:
            return NightStatus(transition.to_status)
    return None


def all_statuses():
    """Возвращает все статусы жизненного цикла ночи.

    Returns:
        list[NightStatus]: все доступные статусы в порядке определения.
    """

    return list(NightStatus)
