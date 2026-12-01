def calculate_attendance(visit: int, total: int) -> float:
    if total <= 0:
        return 0.0
    if visit < 0 or visit > total:
        raise ValueError("Некорректные данные")
    return visit / total * 100