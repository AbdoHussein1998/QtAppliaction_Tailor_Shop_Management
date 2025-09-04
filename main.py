#main.py
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from controller.AppNav import AppNavigationController
from views.MainMenuV import MainMenuView


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Create the main menu view
        self.main_menu = MainMenuView()
        self.controller = AppNavigationController(self.main_menu)
        self.setCentralWidget(self.main_menu)
    
    


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())