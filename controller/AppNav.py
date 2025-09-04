from PySide6 import QtWidgets
from PySide6.QtWidgets import QStackedWidget
from ui.MainMenuUI_ui import Ui_TailorShopManager
from ui.AddCustomer_ui import Ui_AddCustomerWindow
from views.AddCustomerV import AddCustomerView
from views.MainMenuV import MainMenuView   
from typing import Union

from PySide6 import QtWidgets

class AppNavigationController:
    def __init__(self, main_menu: Union[Ui_TailorShopManager,QtWidgets.QWidget]):
        self.main_menu = main_menu
        self.add_customer = AddCustomerView()

        # Find the ScrollArea
        self.main_menu_scroll_area = self.main_menu.findChild(QtWidgets.QScrollArea, "ScrollArea")
        original_contents = self.main_menu_scroll_area.findChild(QtWidgets.QWidget, "ScrollAreaWidgetContents")

        # Create stacked widget
        self.stacked_widgets = QtWidgets.QStackedWidget()
        self.main_menu_scroll_area.takeWidget()  # Detach old widget safely
        self.main_menu_scroll_area.setWidget(self.stacked_widgets)

        # Add another view (e.g. Add Customer)
        self.stacked_widgets.addWidget(original_contents)
        self.stacked_widgets.addWidget(self.add_customer)














        # Connect signals
        self._connect_signals()













    def _connect_signals(self):
        """Only connect signals to handler functions."""

        # Main Menu -> Add Customer
        if hasattr(self.main_menu, "AddCustomerButton"):
            self.main_menu.AddCustomerButton.clicked.connect(self.open_add_customer)

        # Add Customer -> Back to Dashboard
        if hasattr(self.add_customer, "BackButton"):
            self.add_customer.BackButton.clicked.connect(self.back_to_dashboard)



    def open_add_customer(self):
        """Switch to Add Customer page"""
        self.stacked_widgets.setCurrentWidget(self.add_customer)

    def back_to_dashboard(self):
        """Switch back to Dashboard (original ScrollAreaWidgetContents)"""
        self.stacked_widgets.setCurrentIndex(0)  # dashboard is at index 0

     
