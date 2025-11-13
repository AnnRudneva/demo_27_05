from mainform import Ui_MainForm
from PyQt6.QtWidgets import QMainWindow,QListWidgetItem,QMessageBox
from db_work import get_products,delete
from PyQt6.QtCore import Qt
class Main(Ui_MainForm,QMainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.pushButton_add.clicked.connect(self.open_addform)
        self.listWidget.doubleClicked.connect(self.open_alterform)
        self.pushButton_delete.clicked.connect(self.delete)
        self.pushButton_shops.clicked.connect(self.open_shop)
        products = get_products()
        for i in get_products():#получение списка продуктов
            list_i = QListWidgetItem(f"{i[1]} {i[2]}     {i[5]} миинут\n{i[3]}\n{i[4]}\n")
            list_i.setData(Qt.ItemDataRole.UserRole,i[0])
            self.listWidget.addItem(list_i)

    def open_addform(self):
        from addfrom_code import AddForm
        self.close()
        self.a = AddForm()
        self.a.show()
    def open_alterform(self):
        from alterfrom_code import AlterForm
        self.close()
        self.a = AlterForm(self.listWidget.currentItem().data(Qt.ItemDataRole.UserRole))
        self.a.show()
    def delete(self):
        try:
            delete(self.listWidget.currentItem().data(Qt.ItemDataRole.UserRole))
            QMessageBox.information(self, 'Успешная операция', 'Продукт удалён.')
            self.listWidget.clear()
            for i in get_products():
                list_i = QListWidgetItem(f"{i[1]} {i[2]}     {i[5]} миинут\n{i[3]}\n{i[4]}\n")
                list_i.setData(Qt.ItemDataRole.UserRole,i[0])
                self.listWidget.addItem(list_i)
        except Exception as e:
            QMessageBox.critical(self,'Ошибка','Ошибка удаления')

    def open_shop(self):
        from shopform_code import Shop
        self.close()
        self.a = Shop(self.listWidget.currentItem().data(Qt.ItemDataRole.UserRole))
        self.a.show()
