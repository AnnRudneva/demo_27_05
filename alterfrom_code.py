from alterform import Ui_AlterForm
from PyQt6.QtWidgets import QMainWindow,QMessageBox
from db_work import get_materials,get_types,get_type_id,get_material_id,update_product,get_data
class AlterForm(Ui_AlterForm,QMainWindow):
    def __init__(self,id):
        super().__init__()
        self.setupUi(self)
        self.id = id
        for i in get_materials():
            self.comboBox_material.addItem(i[0])
        for i in get_types():
            self.comboBox_type.addItem(i[0])
        i = get_data(self.id)
        self.lineEdit_number.setText(str(i[5]))
        self.lineEdit_name.setText(i[1])
        self.lineEdit_price.setText(str(i[4]))
        self.lineEdit_article.setText(i[2])
        self.comboBox_type.setCurrentText(i[0])
        self.comboBox_material.setCurrentText(i[3])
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

            if price.isdigit() and int(price) > 0:#проверка цены
                update_product(self.id ,type_i, article, price, material, number, name)
                QMessageBox.information(self,'Успешная операция','Продукт обновлён.')
            else:
                QMessageBox.warning(self, 'Ошибка', 'Цена должна быть положительным числом.')
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', 'Ошибка редактирования')
