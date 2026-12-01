def correct_data(visit: int, total: int):
    if total <=0 or visit <0:
        return False
    if visit > total:
        return False
    return True