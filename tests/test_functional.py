import pytest
from src.attendance_project import process_attendance

def test_half_lesson():
    result = process_attendance(10, 20)
    assert result["success"] is True
    assert result["visit"] == 10
    assert result["total"] == 20
    assert result["attendance_percent"] == 50.0

@pytest.mark.parametrize(
    "visit, total, expected_percent",
    [
        (0, 20, 0.0),
        (1, 1, 100.0)
    ]
)

def test_normal_lesson(visit, total, expected_percent ):
    result = process_attendance(visit, total)
    assert result["success"] is True
    assert result["attendance_percent"] == expected_percent

def test_more_lesson():
    result = process_attendance(21, 20)
    assert result["success"] is False
    assert "message" in result

def test_zero_total_lesson():
    result = process_attendance(0, 0)
    assert result["success"] is False
    assert "message" in result

def test_negative_values():
    result = process_attendance(-1, 20)
    assert result["success"] is False
    assert "message" in result

def test_zero_total_and_negative_values():
    result = process_attendance(-1, 0)
    assert result["success"] is False
    assert "message" in result