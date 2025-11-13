from addform import Ui_AddForm
from PyQt6.QtWidgets import QMainWindow,QMessageBox
from db_work import get_materials,get_types,get_type_id,get_material_id,insert_product
class AddForm(Ui_AddForm,QMainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        for i in get_materials():
            self.comboBox_material.addItem(i[0])
        for i in get_types():
            self.comboBox_type.addItem(i[0])
        self.pushButton_exit.clicked.connect(self.exit)
        self.pushButton_add.clicked.connect(self.add)

    def exit(self):
        from mainform_code import Main
        self.close()
        self.m = Main()
        self.m.show()

    def add(self):
        try:
            type_i = get_type_id(self.comboBox_type.currentText())
            material = get_material_id(self.comboBox_material.currentText())
            name = self.lineEdit_name.text()
            article = self.lineEdit_article.text()
            price = self.lineEdit_price.text()
            number = self.lineEdit_number.text()

            if price.isdigit() and price > 0:# проверка цены
                insert_product(type_i, article, price, material, number, name)
                QMessageBox.information(self,'Успешная операция','Продукт добавлен.')
            else:
                QMessageBox.warning(self, 'Ошибка', 'Цена должна быть положительным числом.')
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', 'Ошибка добавления')