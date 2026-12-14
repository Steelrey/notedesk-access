"""NoteDesk — проверка доступа на чтение заметки.

См. README.md для полной спецификации (контракта). Python 3.8+,
без внешних зависимостей.
"""

def can_read_note(user, role, owner, shared_with, workspace_public):
    """Вернуть True, если user может прочитать заметку, иначе False."""
    if not user:
        return False
    # Проверка роли: только member или lead могут получить доступ
    if role not in ("member", "lead"):
        return False
    if role == "lead":
        return True
    if workspace_public:
        return True
    if user == owner or user in shared_with:
        return True
    return False

if __name__ == "__main__":
    # Демонстрация сценариев использования (те самые 4 теста из отчёта)
    print(can_read_note("anna", "lead", owner="boris", shared_with=[], workspace_public=False))   # T01: True
    print(can_read_note("anna", "member", owner="anna", shared_with=[], workspace_public=False)) # T02: True
    print(can_read_note("anna", "member", owner="boris", shared_with=["anna"], workspace_public=False)) # T03: True
    print(can_read_note("anna", "member", owner="boris", shared_with=[], workspace_public=True))  # T04: True

    # Негативные сценарии для самопроверки (должны быть False)
    print(can_read_note(None, "member", owner="boris", shared_with=[], workspace_public=False))   # T05: False
    print(can_read_note(None, "lead", owner="boris", shared_with=[], workspace_public=False))     # T06: False
    print(can_read_note("anna", "admin", owner="boris", shared_with=["anna"], workspace_public=False)) # T07: False
    print(can_read_note("anna", "", owner="boris", shared_with=["anna"], workspace_public=False))     # T08: False
    print(can_read_note("anna", None, owner="boris", shared_with=["anna"], workspace_public=False))   # T09: False
    print(can_read_note("anna", "member", owner="boris", shared_with=[], workspace_public=False))     # T10: False
    print(can_read_note("bob", "member", owner="boris", shared_with=["anna"], workspace_public=False))  # T11: False
    print(can_read_note("anna", "member", owner="boris", shared_with=["anna"], workspace_public=True))  # T12: True
