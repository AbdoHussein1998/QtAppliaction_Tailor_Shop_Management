# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'MainMenuUI.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QMainWindow, QPushButton,
    QScrollArea, QSizePolicy, QSpacerItem, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_TailorShopManager(object):
    def setupUi(self, TailorShopManager):
        if not TailorShopManager.objectName():
            TailorShopManager.setObjectName(u"TailorShopManager")
        TailorShopManager.resize(1200, 800)
        TailorShopManager.setStyleSheet(u"/* Main Application Styles */\n"
"QMainWindow {\n"
"    background-color: #1a1a1a;\n"
"    color: white;\n"
"    font-family: \"Spline Sans\", \"Noto Sans\", sans-serif;\n"
"}\n"
"\n"
"QWidget {\n"
"    background-color: #1a1a1a;\n"
"    color: white;\n"
"}\n"
"\n"
"QLabel {\n"
"    color: white;\n"
"}\n"
"\n"
"/* Header Widget */\n"
"QWidget#HeaderWidget {\n"
"    border-bottom: 1px solid #363636;\n"
"    padding: 12px 40px;\n"
"}\n"
"\n"
"/* Title Label */\n"
"QLabel#TitleLabel {\n"
"    font-size: 18px; \n"
"    font-weight: bold; \n"
"    margin-left: 16px;\n"
"}\n"
"\n"
"/* Dashboard Label */\n"
"QLabel#DashboardLabel {\n"
"    font-size: 32px; \n"
"    font-weight: bold; \n"
"    padding: 16px;\n"
"}\n"
"\n"
"/* Stats Labels */\n"
"QLabel#CustomersLabel, QLabel#ActiveOrdersLabel, QLabel#DeliveriesLabel {\n"
"    font-size: 16px; \n"
"    font-weight: 500;\n"
"background-color: transparent;\n"
"}\n"
"\n"
"QLabel#CustomersValue, QLabel#ActiveOrdersValue, QLabel#DeliveriesValue {\n"
"    font-size: 24px; \n"
""
                        "    font-weight: bold;\n"
"background-color: transparent;\n"
"}\n"
"\n"
"/* Section Headers */\n"
"QLabel#QuickActionsLabel, QLabel#RecentOrdersLabel {\n"
"    font-size: 22px; \n"
"    font-weight: bold; \n"
"    padding: 20px 16px 12px 16px;\n"
"}\n"
"\n"
"QLabel#QuickActionsLabel {\n"
"    padding: 16px 16px 12px 16px;\n"
"}\n"
"\n"
"/* Profile Label */\n"
"QLabel#ProfileLabel {\n"
"    background-color: #4d4d4d;\n"
"    border-radius: 20px;\n"
"    margin-left: 32px;\n"
"}\n"
"\n"
"/* Buttons */\n"
"QPushButton {\n"
"    background-color: #363636;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 20px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #4d4d4d;\n"
"}\n"
"\n"
"/* Navigation Buttons */\n"
"QPushButton#CustomersButton, QPushButton#OrdersButton, \n"
"QPushButton#DeliveryButton, QPushButton#InventoryButton {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"    color: white;\n"
""
                        "    font-size: 14px;\n"
"    font-weight: 500;\n"
"    padding: 8px 16px;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QPushButton#CustomersButton:hover, QPushButton#OrdersButton:hover,\n"
"QPushButton#DeliveryButton:hover, QPushButton#InventoryButton:hover {\n"
"    background-color: #363636;\n"
"}\n"
"\n"
"/* Action Buttons */\n"
"QPushButton#NewOrderButton,\n"
"QPushButton#AddCustomerButton {\n"
"    background-color: black;\n"
"    color: white;\n"
"    border: 4px solid #4d4d4d;\n"
"    border-radius: 20px;\n"
"    padding: 8px 16px;\n"
"    font-weight: bold;\n"
"    font-size: 14px;\n"
"    min-width: 84px;\n"
"}\n"
"\n"
"/* Hover effect */\n"
"QPushButton#NewOrderButton:hover,\n"
"QPushButton#AddCustomerButton:hover {\n"
"    background-color: #1a1a1a;\n"
"    border: 2px solid #777;\n"
"}\n"
"\n"
"/* Pressed/clicked effect */\n"
"QPushButton#NewOrderButton:pressed,\n"
"QPushButton#AddCustomerButton:pressed {\n"
"    background-color: #333;\n"
"    border: 2px solid #999;\n"
"}\n"
"\n"
"\n"
"/* Frames */"
                        "\n"
"QFrame#CustomersFrame, QFrame#OrdersFrame, QFrame#DeliveriesFrame {\n"
"    background-color: #363636;\n"
"    border-radius: 12px;\n"
"    padding: 24px;\n"
"}\n"
"\n"
"/* Scroll Area */\n"
"QScrollArea {\n"
"    border: none;\n"
"    background-color: #1a1a1a;\n"
"}\n"
"\n"
"QScrollArea > QWidget > QWidget {\n"
"    background-color: #1a1a1a;\n"
"}\n"
"\n"
"QScrollBar:vertical {\n"
"    background-color: #2d2d2d;\n"
"    width: 12px;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background-color: #4d4d4d;\n"
"    border-radius: 6px;\n"
"    min-height: 20px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover {\n"
"    background-color: #5d5d5d;\n"
"}\n"
"\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {\n"
"    border: none;\n"
"    background: none;\n"
"}\n"
"\n"
"/* Table Widget */\n"
"QFrame#TableContainer {\n"
"    background-color: transparent;\n"
"    border: none;                  \n"
"}\n"
"\n"
"QTableWidget#OrdersTable {\n"
"    background-colo"
                        "r: #1a1a1a;\n"
"    border: 1px solid #4d4d4d;\n"
"    border-radius: 12px;\n"
"    gridline-color: #4d4d4d;\n"
"    margin: 12px 16px;\n"
"    selection-background-color: #363636;\n"
"    outline: 0; /* removes the inner focus rectangle */\n"
"    padding: 4px; /* ensures content doesn't clip the rounded edges */\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #1a1a1a;\n"
"    color: #e0e0e0;\n"
"    padding: 6px;\n"
"    border: none;\n"
"    border-bottom: 1px solid #4d4d4d;\n"
"}\n"
"\n"
"/* Round the first (left) header cell */\n"
"QHeaderView::section:first {\n"
"    border-top-left-radius: 12px;\n"
"}\n"
"\n"
"/* Round the last (right) header cell */\n"
"QHeaderView::section:last {\n"
"    border-top-right-radius: 12px;\n"
"}\n"
"\n"
"\n"
"QTableWidget#OrdersTable::item {\n"
"    padding: 16px 8px;\n"
"    border-bottom: 1px solid #4d4d4d;\n"
"    color: white;\n"
"}\n"
"\n"
"QTableWidget#OrdersTable::item:selected {\n"
"    background-color: #363636;\n"
"}\n"
"\n"
"QTableWidget#OrdersTa"
                        "ble::item:hover {\n"
"    background-color: #2d2d2d;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #2d2d2d;\n"
"    color: white;\n"
"    padding: 12px 16px;\n"
"    border: none;\n"
"    font-weight: 500;\n"
"    border-bottom: 1px solid #4d4d4d;\n"
"    border-right: 1px solid #4d4d4d;\n"
"}\n"
"\n"
"QHeaderView::section:last {\n"
"    border-right: none;\n"
"}\n"
"\n"
"QHeaderView::section:hover {\n"
"    background-color: #3d3d3d;\n"
"}\n"
"")
        self.MainMenuCentralWidget = QWidget(TailorShopManager)
        self.MainMenuCentralWidget.setObjectName(u"MainMenuCentralWidget")
        self.MainLayout = QVBoxLayout(self.MainMenuCentralWidget)
        self.MainLayout.setSpacing(0)
        self.MainLayout.setObjectName(u"MainLayout")
        self.MainLayout.setContentsMargins(0, 0, 0, 0)
        self.HeaderLayout = QHBoxLayout()
        self.HeaderLayout.setObjectName(u"HeaderLayout")
        self.HeaderLayout.setContentsMargins(40, 12, 40, 12)
        self.LogoLabel = QLabel(self.MainMenuCentralWidget)
        self.LogoLabel.setObjectName(u"LogoLabel")
        self.LogoLabel.setMinimumSize(QSize(16, 16))
        self.LogoLabel.setMaximumSize(QSize(16, 16))
        self.LogoLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.HeaderLayout.addWidget(self.LogoLabel)

        self.TitleLabel = QLabel(self.MainMenuCentralWidget)
        self.TitleLabel.setObjectName(u"TitleLabel")

        self.HeaderLayout.addWidget(self.TitleLabel)

        self.HeaderSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.HeaderLayout.addItem(self.HeaderSpacer)

        self.CustomersButton = QPushButton(self.MainMenuCentralWidget)
        self.CustomersButton.setObjectName(u"CustomersButton")

        self.HeaderLayout.addWidget(self.CustomersButton)

        self.OrdersButton = QPushButton(self.MainMenuCentralWidget)
        self.OrdersButton.setObjectName(u"OrdersButton")

        self.HeaderLayout.addWidget(self.OrdersButton)

        self.DeliveryButton = QPushButton(self.MainMenuCentralWidget)
        self.DeliveryButton.setObjectName(u"DeliveryButton")

        self.HeaderLayout.addWidget(self.DeliveryButton)

        self.InventoryButton = QPushButton(self.MainMenuCentralWidget)
        self.InventoryButton.setObjectName(u"InventoryButton")

        self.HeaderLayout.addWidget(self.InventoryButton)

        self.ProfileLabel = QLabel(self.MainMenuCentralWidget)
        self.ProfileLabel.setObjectName(u"ProfileLabel")
        self.ProfileLabel.setMinimumSize(QSize(40, 40))
        self.ProfileLabel.setMaximumSize(QSize(40, 40))
        self.ProfileLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.HeaderLayout.addWidget(self.ProfileLabel)


        self.MainLayout.addLayout(self.HeaderLayout)

        self.ScrollArea = QScrollArea(self.MainMenuCentralWidget)
        self.ScrollArea.setObjectName(u"ScrollArea")
        self.ScrollArea.setWidgetResizable(True)
        self.ScrollAreaWidgetContents = QWidget()
        self.ScrollAreaWidgetContents.setObjectName(u"ScrollAreaWidgetContents")
        self.ScrollAreaWidgetContents.setGeometry(QRect(0, 0, 1188, 763))
        self.ContentLayout = QVBoxLayout(self.ScrollAreaWidgetContents)
        self.ContentLayout.setObjectName(u"ContentLayout")
        self.ContentLayout.setContentsMargins(160, 20, 160, 20)
        self.DashboardLabel = QLabel(self.ScrollAreaWidgetContents)
        self.DashboardLabel.setObjectName(u"DashboardLabel")

        self.ContentLayout.addWidget(self.DashboardLabel)

        self.StatsLayout = QHBoxLayout()
        self.StatsLayout.setSpacing(16)
        self.StatsLayout.setObjectName(u"StatsLayout")
        self.CustomersFrame = QFrame(self.ScrollAreaWidgetContents)
        self.CustomersFrame.setObjectName(u"CustomersFrame")
        self.CustomersFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.CustomersFrameLayout = QVBoxLayout(self.CustomersFrame)
        self.CustomersFrameLayout.setObjectName(u"CustomersFrameLayout")
        self.CustomersLabel = QLabel(self.CustomersFrame)
        self.CustomersLabel.setObjectName(u"CustomersLabel")

        self.CustomersFrameLayout.addWidget(self.CustomersLabel)

        self.CustomersValue = QLabel(self.CustomersFrame)
        self.CustomersValue.setObjectName(u"CustomersValue")

        self.CustomersFrameLayout.addWidget(self.CustomersValue)


        self.StatsLayout.addWidget(self.CustomersFrame)

        self.OrdersFrame = QFrame(self.ScrollAreaWidgetContents)
        self.OrdersFrame.setObjectName(u"OrdersFrame")
        self.OrdersFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.OrdersFrameLayout = QVBoxLayout(self.OrdersFrame)
        self.OrdersFrameLayout.setObjectName(u"OrdersFrameLayout")
        self.ActiveOrdersLabel = QLabel(self.OrdersFrame)
        self.ActiveOrdersLabel.setObjectName(u"ActiveOrdersLabel")

        self.OrdersFrameLayout.addWidget(self.ActiveOrdersLabel)

        self.ActiveOrdersValue = QLabel(self.OrdersFrame)
        self.ActiveOrdersValue.setObjectName(u"ActiveOrdersValue")

        self.OrdersFrameLayout.addWidget(self.ActiveOrdersValue)


        self.StatsLayout.addWidget(self.OrdersFrame)

        self.DeliveriesFrame = QFrame(self.ScrollAreaWidgetContents)
        self.DeliveriesFrame.setObjectName(u"DeliveriesFrame")
        self.DeliveriesFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.DeliveriesFrameLayout = QVBoxLayout(self.DeliveriesFrame)
        self.DeliveriesFrameLayout.setObjectName(u"DeliveriesFrameLayout")
        self.DeliveriesLabel = QLabel(self.DeliveriesFrame)
        self.DeliveriesLabel.setObjectName(u"DeliveriesLabel")

        self.DeliveriesFrameLayout.addWidget(self.DeliveriesLabel)

        self.DeliveriesValue = QLabel(self.DeliveriesFrame)
        self.DeliveriesValue.setObjectName(u"DeliveriesValue")

        self.DeliveriesFrameLayout.addWidget(self.DeliveriesValue)


        self.StatsLayout.addWidget(self.DeliveriesFrame)


        self.ContentLayout.addLayout(self.StatsLayout)

        self.QuickActionsLabel = QLabel(self.ScrollAreaWidgetContents)
        self.QuickActionsLabel.setObjectName(u"QuickActionsLabel")

        self.ContentLayout.addWidget(self.QuickActionsLabel)

        self.ActionsLayout = QHBoxLayout()
        self.ActionsLayout.setObjectName(u"ActionsLayout")
        self.ActionsLayout.setContentsMargins(16, -1, 16, -1)
        self.NewOrderButton = QPushButton(self.ScrollAreaWidgetContents)
        self.NewOrderButton.setObjectName(u"NewOrderButton")

        self.ActionsLayout.addWidget(self.NewOrderButton)

        self.AddCustomerButton = QPushButton(self.ScrollAreaWidgetContents)
        self.AddCustomerButton.setObjectName(u"AddCustomerButton")
        self.AddCustomerButton.setStyleSheet(u"")

        self.ActionsLayout.addWidget(self.AddCustomerButton)

        self.ActionsSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.ActionsLayout.addItem(self.ActionsSpacer)


        self.ContentLayout.addLayout(self.ActionsLayout)

        self.RecentOrdersLabel = QLabel(self.ScrollAreaWidgetContents)
        self.RecentOrdersLabel.setObjectName(u"RecentOrdersLabel")

        self.ContentLayout.addWidget(self.RecentOrdersLabel)

        self.TableFrame = QFrame(self.ScrollAreaWidgetContents)
        self.TableFrame.setObjectName(u"TableFrame")
        self.TableFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.TableFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.TableFrame)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.OrdersTable = QTableWidget(self.TableFrame)
        if (self.OrdersTable.columnCount() < 5):
            self.OrdersTable.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.OrdersTable.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.OrdersTable.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.OrdersTable.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.OrdersTable.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.OrdersTable.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        if (self.OrdersTable.rowCount() < 5):
            self.OrdersTable.setRowCount(5)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.OrdersTable.setVerticalHeaderItem(0, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.OrdersTable.setVerticalHeaderItem(1, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.OrdersTable.setVerticalHeaderItem(2, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.OrdersTable.setVerticalHeaderItem(3, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.OrdersTable.setVerticalHeaderItem(4, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.OrdersTable.setItem(0, 0, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.OrdersTable.setItem(0, 1, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.OrdersTable.setItem(0, 2, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.OrdersTable.setItem(0, 3, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.OrdersTable.setItem(0, 4, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.OrdersTable.setItem(1, 0, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.OrdersTable.setItem(1, 1, __qtablewidgetitem16)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.OrdersTable.setItem(1, 2, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.OrdersTable.setItem(1, 3, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.OrdersTable.setItem(1, 4, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.OrdersTable.setItem(2, 0, __qtablewidgetitem20)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.OrdersTable.setItem(2, 1, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.OrdersTable.setItem(2, 2, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.OrdersTable.setItem(2, 3, __qtablewidgetitem23)
        __qtablewidgetitem24 = QTableWidgetItem()
        self.OrdersTable.setItem(2, 4, __qtablewidgetitem24)
        __qtablewidgetitem25 = QTableWidgetItem()
        self.OrdersTable.setItem(3, 0, __qtablewidgetitem25)
        __qtablewidgetitem26 = QTableWidgetItem()
        self.OrdersTable.setItem(3, 1, __qtablewidgetitem26)
        __qtablewidgetitem27 = QTableWidgetItem()
        self.OrdersTable.setItem(3, 2, __qtablewidgetitem27)
        __qtablewidgetitem28 = QTableWidgetItem()
        self.OrdersTable.setItem(3, 3, __qtablewidgetitem28)
        __qtablewidgetitem29 = QTableWidgetItem()
        self.OrdersTable.setItem(3, 4, __qtablewidgetitem29)
        __qtablewidgetitem30 = QTableWidgetItem()
        self.OrdersTable.setItem(4, 0, __qtablewidgetitem30)
        __qtablewidgetitem31 = QTableWidgetItem()
        self.OrdersTable.setItem(4, 1, __qtablewidgetitem31)
        __qtablewidgetitem32 = QTableWidgetItem()
        self.OrdersTable.setItem(4, 2, __qtablewidgetitem32)
        __qtablewidgetitem33 = QTableWidgetItem()
        self.OrdersTable.setItem(4, 3, __qtablewidgetitem33)
        __qtablewidgetitem34 = QTableWidgetItem()
        self.OrdersTable.setItem(4, 4, __qtablewidgetitem34)
        self.OrdersTable.setObjectName(u"OrdersTable")
        self.OrdersTable.setMinimumSize(QSize(0, 300))
        self.OrdersTable.setAlternatingRowColors(False)
        self.OrdersTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.OrdersTable.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.OrdersTable.setShowGrid(False)
        self.OrdersTable.setSortingEnabled(False)
        self.OrdersTable.horizontalHeader().setVisible(True)
        self.OrdersTable.horizontalHeader().setProperty(u"showSortIndicator", False)
        self.OrdersTable.horizontalHeader().setStretchLastSection(True)
        self.OrdersTable.verticalHeader().setVisible(False)
        self.OrdersTable.verticalHeader().setStretchLastSection(True)

        self.horizontalLayout.addWidget(self.OrdersTable)


        self.ContentLayout.addWidget(self.TableFrame)

        self.VerticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.ContentLayout.addItem(self.VerticalSpacer)

        self.ScrollArea.setWidget(self.ScrollAreaWidgetContents)

        self.MainLayout.addWidget(self.ScrollArea)

        TailorShopManager.setCentralWidget(self.MainMenuCentralWidget)

        self.retranslateUi(TailorShopManager)

        QMetaObject.connectSlotsByName(TailorShopManager)
    # setupUi

    def retranslateUi(self, TailorShopManager):
        TailorShopManager.setWindowTitle(QCoreApplication.translate("TailorShopManager", u"Tailor Shop Manager", None))
        self.LogoLabel.setText(QCoreApplication.translate("TailorShopManager", u"\u26a1", None))
        self.TitleLabel.setText(QCoreApplication.translate("TailorShopManager", u"Tailor Shop Manager", None))
        self.CustomersButton.setText(QCoreApplication.translate("TailorShopManager", u"Customers", None))
        self.OrdersButton.setText(QCoreApplication.translate("TailorShopManager", u"Orders", None))
        self.DeliveryButton.setText(QCoreApplication.translate("TailorShopManager", u"Delivery", None))
        self.InventoryButton.setText(QCoreApplication.translate("TailorShopManager", u"Inventory", None))
        self.ProfileLabel.setText("")
        self.DashboardLabel.setText(QCoreApplication.translate("TailorShopManager", u"Dashboard", None))
        self.CustomersLabel.setText(QCoreApplication.translate("TailorShopManager", u"Total Customers", None))
        self.CustomersValue.setText(QCoreApplication.translate("TailorShopManager", u"120", None))
        self.ActiveOrdersLabel.setText(QCoreApplication.translate("TailorShopManager", u"Active Orders", None))
        self.ActiveOrdersValue.setText(QCoreApplication.translate("TailorShopManager", u"35", None))
        self.DeliveriesLabel.setText(QCoreApplication.translate("TailorShopManager", u"Upcoming Deliveries", None))
        self.DeliveriesValue.setText(QCoreApplication.translate("TailorShopManager", u"12", None))
        self.QuickActionsLabel.setText(QCoreApplication.translate("TailorShopManager", u"Quick Actions", None))
        self.NewOrderButton.setText(QCoreApplication.translate("TailorShopManager", u"New Order", None))
        self.AddCustomerButton.setText(QCoreApplication.translate("TailorShopManager", u"Add Customer", None))
        self.RecentOrdersLabel.setText(QCoreApplication.translate("TailorShopManager", u"Recent Orders", None))
        ___qtablewidgetitem = self.OrdersTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("TailorShopManager", u"Order ID", None));
        ___qtablewidgetitem1 = self.OrdersTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("TailorShopManager", u"Customer", None));
        ___qtablewidgetitem2 = self.OrdersTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("TailorShopManager", u"Status", None));
        ___qtablewidgetitem3 = self.OrdersTable.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("TailorShopManager", u"Total", None));
        ___qtablewidgetitem4 = self.OrdersTable.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("TailorShopManager", u"Date", None));

        __sortingEnabled = self.OrdersTable.isSortingEnabled()
        self.OrdersTable.setSortingEnabled(False)
        ___qtablewidgetitem5 = self.OrdersTable.item(0, 0)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("TailorShopManager", u"#12345", None));
        ___qtablewidgetitem6 = self.OrdersTable.item(0, 1)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("TailorShopManager", u"Ethan Harper", None));
        ___qtablewidgetitem7 = self.OrdersTable.item(0, 2)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("TailorShopManager", u"Processing", None));
        ___qtablewidgetitem8 = self.OrdersTable.item(0, 3)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("TailorShopManager", u"$250", None));
        ___qtablewidgetitem9 = self.OrdersTable.item(0, 4)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("TailorShopManager", u"2024-07-26", None));
        ___qtablewidgetitem10 = self.OrdersTable.item(1, 0)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("TailorShopManager", u"#12346", None));
        ___qtablewidgetitem11 = self.OrdersTable.item(1, 1)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("TailorShopManager", u"Olivia Bennett", None));
        ___qtablewidgetitem12 = self.OrdersTable.item(1, 2)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("TailorShopManager", u"Completed", None));
        ___qtablewidgetitem13 = self.OrdersTable.item(1, 3)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("TailorShopManager", u"$300", None));
        ___qtablewidgetitem14 = self.OrdersTable.item(1, 4)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("TailorShopManager", u"2024-07-25", None));
        ___qtablewidgetitem15 = self.OrdersTable.item(2, 0)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("TailorShopManager", u"#12347", None));
        ___qtablewidgetitem16 = self.OrdersTable.item(2, 1)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("TailorShopManager", u"Liam Carter", None));
        ___qtablewidgetitem17 = self.OrdersTable.item(2, 2)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("TailorShopManager", u"Processing", None));
        ___qtablewidgetitem18 = self.OrdersTable.item(2, 3)
        ___qtablewidgetitem18.setText(QCoreApplication.translate("TailorShopManager", u"$180", None));
        ___qtablewidgetitem19 = self.OrdersTable.item(2, 4)
        ___qtablewidgetitem19.setText(QCoreApplication.translate("TailorShopManager", u"2024-07-24", None));
        ___qtablewidgetitem20 = self.OrdersTable.item(3, 0)
        ___qtablewidgetitem20.setText(QCoreApplication.translate("TailorShopManager", u"#12348", None));
        ___qtablewidgetitem21 = self.OrdersTable.item(3, 1)
        ___qtablewidgetitem21.setText(QCoreApplication.translate("TailorShopManager", u"Sophia Evans", None));
        ___qtablewidgetitem22 = self.OrdersTable.item(3, 2)
        ___qtablewidgetitem22.setText(QCoreApplication.translate("TailorShopManager", u"Pending", None));
        ___qtablewidgetitem23 = self.OrdersTable.item(3, 3)
        ___qtablewidgetitem23.setText(QCoreApplication.translate("TailorShopManager", u"$400", None));
        ___qtablewidgetitem24 = self.OrdersTable.item(3, 4)
        ___qtablewidgetitem24.setText(QCoreApplication.translate("TailorShopManager", u"2024-07-23", None));
        ___qtablewidgetitem25 = self.OrdersTable.item(4, 0)
        ___qtablewidgetitem25.setText(QCoreApplication.translate("TailorShopManager", u"#12349", None));
        ___qtablewidgetitem26 = self.OrdersTable.item(4, 1)
        ___qtablewidgetitem26.setText(QCoreApplication.translate("TailorShopManager", u"Noah Foster", None));
        ___qtablewidgetitem27 = self.OrdersTable.item(4, 2)
        ___qtablewidgetitem27.setText(QCoreApplication.translate("TailorShopManager", u"Completed", None));
        ___qtablewidgetitem28 = self.OrdersTable.item(4, 3)
        ___qtablewidgetitem28.setText(QCoreApplication.translate("TailorShopManager", u"$220", None));
        ___qtablewidgetitem29 = self.OrdersTable.item(4, 4)
        ___qtablewidgetitem29.setText(QCoreApplication.translate("TailorShopManager", u"2024-07-22", None));
        self.OrdersTable.setSortingEnabled(__sortingEnabled)

    # retranslateUi

