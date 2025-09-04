#views/MainMenuView.py
from PySide6 import QtWidgets
from config import get_ui_file
from ui.MainMenuUI_ui import Ui_TailorShopManager



class MainMenuView(QtWidgets.QMainWindow, Ui_TailorShopManager):
    def __init__(self):
        super().__init__()
        self.setupUi(self)  # Setup widgets from UI file
        self.setMaximumSize(16777215, 16777215)
        self.setMinimumSize(800, 600)




