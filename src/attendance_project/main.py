from src.attendance_project import correct_data
from src.attendance_project import calculate_attendance

visited = 15
total = 20

def main():
    print(f"Посещено {visited} из {total} занятий")
    if correct_data(visited, total):
        proz = calculate_attendance(visited, total)
        print(f"Процент посещаемости: {proz: .2f}")
    else:
        print("Некорректные данные")


if __name__ == "__main__":
    main()