import sys
from PySide6.QtWidgets import QApplication, QLabel
app = QApplication(sys.argv)
window = QLabel("PySide6 работает!")
window.setWindowTitle("Проверка Qt")
window.resize(300, 100)
window.show()
app.exec()