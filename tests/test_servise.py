import pytest
from src.attendance_project import calculate_attendance

def test_normal():
    assert calculate_attendance(15, 20) == 75.0

def test_max():
    assert calculate_attendance(20, 20) == 100.0

def test_null():
    assert calculate_attendance(0, 20) == 0.0