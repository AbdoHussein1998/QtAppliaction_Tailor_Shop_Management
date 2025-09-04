#controller/MainMenuController.py
from PySide6 import QtWidgets
from ui.MainMenuUI_ui import Ui_TailorShopManager
from views.AddCustomerV import AddCustomerView


class MainMenuController():
    def __init__(self, view: Ui_TailorShopManager):
        self.view = view
        self._connect_signals()

    def _connect_signals(self):
        self.view.AddCustomerButton.clicked.connect(self.open_add_customer_page)

    def open_add_customer_page(self):
        content_layout = self.view.ScrollArea.widget()
        self.view.ScrollArea.setWidget(AddCustomerView())

