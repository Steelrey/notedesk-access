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
    # Демонстрация сценариев использования.
    print(can_read_note("anna", "lead", owner="boris", shared_with=[], workspace_public=False))
    print(can_read_note("anna", "member", owner="anna", shared_with=[], workspace_public=False))
    print(can_read_note("anna", "member", owner="boris", shared_with=["anna"], workspace_public=False))
    print(can_read_note("anna", "member", owner="boris", shared_with=[], workspace_public=True))
