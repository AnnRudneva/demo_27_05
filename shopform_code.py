from shopform import Ui_ShopForm
from PyQt6.QtWidgets import QMainWindow
from db_work import get_shops
class Shop(Ui_ShopForm,QMainWindow):
    def __init__(self,id):
        super().__init__()
        self.setupUi(self)
        self.id = id
        self.pushButton_exit.clicked.connect(self.exit)
        for i in get_shops(self.id):#выгрузка цехов
            self.listWidget.addItem(f"{i[0]} необходимо человек:{i[1]} минут:{i[2]}\n")

    def exit(self):
        from mainform_code import Main
        self.close()
        self.m = Main()
        self.m.show()