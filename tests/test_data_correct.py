import pytest
from src.attendance_project import correct_data

def test_correct_normal():
    assert correct_data(10, 20) is True

def test_correct_null():
    assert correct_data(0, 20) is True

def test_incorrect():
    assert correct_data(0, 0) is False