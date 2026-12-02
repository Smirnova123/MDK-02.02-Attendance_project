def correct_data(visit: int, total: int) -> bool:
    if total <=0 or visit <0 or total < 0:
        return False
    if visit > total:
        return False
    return True