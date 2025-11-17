from typing import List
from src.domain.models import RawRow, ProcessedRow


def process_rows(rows: List[RawRow]) -> List[ProcessedRow]:
    # 1. Разделить по значению D
    M, L, S, No = [], [], [], []
    for r in rows:
        d = (r.D or "").strip()
        if "M" in d:
            M.append(r)
        elif "L" in d:
            L.append(r)
        elif "S" in d:
            S.append(r)
        else:  # "No" или пусто/другое
            No.append(r)

    # 2. Сортировка не требуется — порядок групп не важен, лишь состав
    groups: List[List[RawRow]] = []

    # 3. Формируем группы — целевое: 170, но не больше, чем возможно
    TARGET_GROUPS = 170
    GROUP_SIZE = 5

    # Вспомогательная функция для безопасного извлечения
    def pop_n(lst: List, n: int) -> List:
        n = min(n, len(lst))
        return [lst.pop() for _ in range(n)]

    # Шаг 1: M + 4×No (приоритет M)
    while M and len(No) >= 4 and len(groups) < TARGET_GROUPS:
        group = pop_n(M, 1) + pop_n(No, 4)
        groups.append(group)

    # Шаг 2: L + 4×No
    while L and len(No) >= 4 and len(groups) < TARGET_GROUPS:
        group = pop_n(L, 1) + pop_n(No, 4)
        groups.append(group)

    # Шаг 3: S + 4×No
    while S and len(No) >= 4 and len(groups) < TARGET_GROUPS:
        group = pop_n(S, 1) + pop_n(No, 4)
        groups.append(group)

    # Шаг 4: S + S + 3×No  (только S, т.к. L/M уже закончились)
    while len(S) >= 2 and len(No) >= 3 and len(groups) < TARGET_GROUPS:
        group = pop_n(S, 2) + pop_n(No, 3)
        groups.append(group)

    # Шаг 5: Любые остатки: дозаполняем до 5 из доступных
    remaining = M + L + S + No  # всё, что осталось
    while remaining and len(groups) < TARGET_GROUPS:
        need = GROUP_SIZE
        group = []
        # Берём по одному, пока не наберём 5
        while need > 0 and remaining:
            group.append(remaining.pop())
            need -= 1
        # Если не хватило — дополняем пустышками (или пропускаем, но лучше не делать недогруппы)
        while len(group) < GROUP_SIZE:
            # Добавляем копию последнего, если есть, иначе заглушку (лучше не делать)
            if group:
                group.append(group[-1])  # дубль — лучше, чем пустая строка
            else:
                break
        if group:
            groups.append(group)

    # 4. Формируем выход: каждой группе — номер, всем участникам — этот номер в A
    result: List[ProcessedRow] = []
    for i, group in enumerate(groups, start=1):
        group_num = str(i)
        for row in group[:5]:  # гарантируем 5
            result.append(ProcessedRow(
                A=group_num,
                B=row.B,
                C=row.C,
                D=row.D,
                E=row.E,
                F=row.F,
                G=row.G,
                H=row.H,
            ))
    return result
