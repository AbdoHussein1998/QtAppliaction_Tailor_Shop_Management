#views/AddCustomerView.py

from PySide6 import QtWidgets
from ui.AddCustomer_ui import Ui_AddCustomerWindow
from controller.AddCustomerC import AddCustomerController

class AddCustomerView(QtWidgets.QWidget, Ui_AddCustomerWindow):
    def __init__(self,):
        super().__init__()
        self.setupUi(self)
        self.setMaximumSize(16777215, 16777215)
        self.setMinimumSize(800, 600)
        # self.controller = AddCustomerController(self)
        