import sys
from PyQt6.QtWidgets import QApplication, QWidget

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("My PyQt6 Window")
window.resize(400, 300)

window.show()
sys.exit(app.exec())
