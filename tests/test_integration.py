import pytest
from src.attendance_project import process_attendance

def test_modul_work():
    result = process_attendance(15, 20)
    assert result["success"] is True
    assert  result["attendance_percent"] == 75.0

@pytest.mark.parametrize(
    "visit, total, expected_percent",
    [
        (20, 20, 100.0),
        (10, 20, 50.0)
    ]
)

def test_normal_lesson(visit, total, expected_percent ):
    result = process_attendance(visit, total)
    assert result["success"] is True
    assert result["attendance_percent"] == expected_percent

@pytest.mark.parametrize(
    "visit, total",
    [
        (-1, 20),
        (0, 0),
        (21, 20)
    ]
)

def test_innormal_correct_data(visit, total):
    result = process_attendance(visit, total)
    assert result["success"] is False
    assert "message" in result
