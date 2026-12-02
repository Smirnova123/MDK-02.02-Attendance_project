import sys
from PySide6.QtCore import QObject, Signal
from PySide6.QtWidgets import (
    QApplication, 
    QMainWindow, 
    QMessageBox
)
from .ui_main_window import Ui_MainWindow

# Отклик на действия пользователя
class AttendanceService(QObject):
    # Собственный сигнал для передачи результата в интерфейс
    result_ready = Signal(str)

    def register_visit(self, name: str, group: str, status: str):
        
        #Выполняет операцию регистрации посещения.
        #Формирует строку результата и отправляет её через сигнал.
        
        message = f"Посещение зарегистрировано: {name}, группа {group}, статус - {status.lower()}"
        self.result_ready.emit(message)



# Главное окно (Интерфейс)
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Создаем объект интерфейса
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        # Создаем объект 
        self.service = AttendanceService()
        
        # Заполняем выпадающий список групп (если не сделал этого в Designer)
        self.ui.comboBox_group.addItems([
            "С7124Б",
            "С7124К"
        ])
        
        # Заполняем выпадающий список статусов
        self.ui.comboBox_status.addItems([
            "Присутствует",
            "Отсутствует"
        ])

        # Подключаем сигнал нажатия на кнопку к методу отклика
        self.ui.pushButton_register.clicked.connect(self.register_visit)
        
        # Подключаем сигнал от сервиса к методу показа результата
        self.service.result_ready.connect(self.show_result)

    def register_visit(self):
        
        # Получаем данные из полей и удаляем пробелы по краям
        name = self.ui.lineEdit_name.text().strip()
        group = self.ui.comboBox_group.currentText()
        status = self.ui.comboBox_status.currentText()

        # Проверка имени
        if not name:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите имя студента!"
            )
            return

        # Если проверки пройдены, вызываем метод отклика
        self.service.register_visit(name, group, status)

    def show_result(self, message: str):
        #Метод для отображения результата, вызывается по сигналу
        # Выводим результат в метку на форме
        self.ui.label_result.setText(message)
        
        # Показываем информационное сообщение
        QMessageBox.information(
            self,
            "Заказ оформлен",  # Методичка просит это название, но можно написать "Посещение зарегистрировано"
            message
        )



# 3. Запуск приложения

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())