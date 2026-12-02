from src.attendance_project import correct_data
from src.attendance_project import calculate_attendance

def process_attendance (visit: int, total: int) -> dict:
    if total <= 0:
        return {"success": False, "message": "Некорректные данные"}
    if visit < 0 or total < 0:
        return {"success": False, "message": "Некорректные двнные"}
    if visit > total:
        return {"success": False, "message": "Некорректные данные"}  
    percent = calculate_attendance(visit, total)
    return {
        "success" : True,
        "visit" : visit,
        "total" : total,
        "attendance_percent" : float(percent)
    }
