import sys
from PyQt6.QtWidgets import QApplication
from mainform_code import Main
app = QApplication(sys.argv)
m = Main()
m.show()
sys.exit(app.exec())