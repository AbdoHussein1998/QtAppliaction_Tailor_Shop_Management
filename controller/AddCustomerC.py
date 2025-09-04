
from ui.AddCustomer_ui import Ui_AddCustomerWindow
 

class AddCustomerController():
    def __init__(self, view: Ui_AddCustomerWindow):
        self.view = view
        self._connect_signals()
    
    
    def _connect_signals(self):
        self.view.BackButton.clicked.connect(self.back_to_main_menu)


    def back_to_main_menu(self):
        print("Back to main menu")