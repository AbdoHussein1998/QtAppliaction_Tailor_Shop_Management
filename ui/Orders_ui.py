# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Orders.ui'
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QDateEdit,
    QFormLayout, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMainWindow, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_OrdersWindow(object):
    def setupUi(self, OrdersWindow):
        if not OrdersWindow.objectName():
            OrdersWindow.setObjectName(u"OrdersWindow")
        OrdersWindow.resize(1400, 900)
        OrdersWindow.setStyleSheet(u"/* Main Application Styles - Dark Theme */\n"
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
"/* Header Widget */\n"
"QWidget#HeaderWidget {\n"
"    border-bottom: 1px solid #363636;\n"
"    padding: 12px 40px;\n"
"    background-color: #1a1a1a;\n"
"}\n"
"\n"
"/* Logo Label */\n"
"QLabel#LogoLabel {\n"
"    color: white;\n"
"    font-size: 16px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"/* Title Label */\n"
"QLabel#TitleLabel {\n"
"    font-size: 18px;\n"
"    font-weight: bold;\n"
"    margin-left: 16px;\n"
"    color: white;\n"
"}\n"
"\n"
"/* Profile Label */\n"
"QLabel#ProfileLabel {\n"
"    background-color: #4d4d4d;\n"
"    border-radius: 20px;\n"
"    margin-left: 32px;\n"
"}\n"
"\n"
"/* Sidebar Widget */\n"
"QWidget#SidebarWidget {\n"
"    background-color: #1a1a1a;\n"
"    padding: 0px;\n"
"}\n"
"\n"
"/* Section Labels "
                        "*/\n"
"QLabel#OrdersLabel {\n"
"    font-size: 22px;\n"
"    font-weight: bold;\n"
"    color: white;\n"
"    padding: 20px 16px 12px 16px;\n"
"}\n"
"\n"
"QLabel#AllOrdersLabel {\n"
"    font-size: 32px;\n"
"    font-weight: bold;\n"
"    color: white;\n"
"    padding: 16px;\n"
"    margin-bottom: 8px;\n"
"}\n"
"\n"
"QLabel#OrderDetailsLabel {\n"
"    font-size: 22px;\n"
"    font-weight: bold;\n"
"    color: white;\n"
"    padding: 20px 16px 12px 16px;\n"
"}\n"
"\n"
"QLabel#FromDateLabel, QLabel#ToDateLabel {\n"
"    font-size: 16px;\n"
"    font-weight: 500;\n"
"    color: white;\n"
"    padding: 8px 16px;\n"
"    margin-top: 8px;\n"
"}\n"
"\n"
"/* Search Container */\n"
"QWidget#SearchContainer {\n"
"    background-color: #363636;\n"
"    border-radius: 12px;\n"
"    border: none;\n"
"    margin: 12px 16px;\n"
"}\n"
"\n"
"/* Search Icon */\n"
"QLabel#SearchIcon {\n"
"    background-color: #363636;\n"
"    color: #adadad;\n"
"    font-size: 18px;\n"
"    border-top-left-radius: 12px;\n"
"    border-bottom-le"
                        "ft-radius: 12px;\n"
"    border-right: none;\n"
"}\n"
"\n"
"/* Search Inputs */\n"
"QLineEdit#SearchInput {\n"
"    background-color: #363636;\n"
"    color: white;\n"
"    border: none;\n"
"    border-top-right-radius: 12px;\n"
"    border-bottom-right-radius: 12px;\n"
"    border-top-left-radius: 0px;\n"
"    border-bottom-left-radius: 0px;\n"
"    padding: 12px 16px;\n"
"    font-size: 16px;\n"
"    font-weight: normal;\n"
"    min-height: 24px;\n"
"}\n"
"\n"
"QLineEdit#CustomerSearchInput {\n"
"    background-color: #363636;\n"
"    color: white;\n"
"    border: 1px solid #4d4d4d;\n"
"    border-radius: 12px;\n"
"    padding: 15px;\n"
"    font-size: 16px;\n"
"    font-weight: normal;\n"
"    min-height: 20px;\n"
"    margin: 12px 16px;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    background-color: #363636;\n"
"    border: 1px solid #5d5d5d;\n"
"    outline: none;\n"
"}\n"
"\n"
"QLineEdit::placeholder {\n"
"    color: #adadad;\n"
"}\n"
"\n"
"/* ComboBoxes */\n"
"QComboBox#StatusComboBox {\n"
"    background-co"
                        "lor: #363636;\n"
"    color: white;\n"
"    border: 1px solid #4d4d4d;\n"
"    border-radius: 12px;\n"
"    padding: 15px;\n"
"    font-size: 16px;\n"
"    font-weight: normal;\n"
"    min-height: 20px;\n"
"    margin: 12px 16px;\n"
"}\n"
"\n"
"QComboBox#StatusComboBox::drop-down {\n"
"    border: none;\n"
"    width: 30px;\n"
"}\n"
"\n"
"QComboBox#StatusComboBox QAbstractItemView {\n"
"    background-color: #363636;\n"
"    color: white;\n"
"    border: 1px solid #4d4d4d;\n"
"    border-radius: 8px;\n"
"    selection-background-color: #4d4d4d;\n"
"}\n"
"\n"
"/* Override the default arrow */\n"
"QComboBox#StatusComboBox::down-arrow {\n"
"    width: 0;\n"
"    height: 0;\n"
" \n"
"    border-left: 6px solid transparent;\n"
"    border-right: 6px solid transparent;\n"
"    border-top: 8px solid #adadad;\n"
"    margin-right: 8px;\n"
"}\n"
"\n"
"/* Position the arrow inside the box */\n"
"QComboBox#StatusComboBox::down-arrow:on {   /* optional: pressed state */\n"
"    border-top-color: #666;\n"
"}\n"
"\n"
"\n"
""
                        "/* Date Edit Widgets */\n"
"QDateEdit#FromDateEdit, QDateEdit#ToDateEdit {\n"
"    background-color: #363636;\n"
"    color: white;\n"
"    border: 1px solid #4d4d4d;\n"
"    border-radius: 12px;\n"
"    padding: 15px;\n"
"    font-size: 16px;\n"
"    font-weight: normal;\n"
"    min-height: 20px;\n"
"    margin: 12px 16px;\n"
"}\n"
"\n"
"QDateEdit#FromDateEdit::drop-down, QDateEdit#ToDateEdit::drop-down {\n"
"    border: none;\n"
"    width: 30px;\n"
"}\n"
"\n"
"QDateEdit#FromDateEdit::down-arrow, QDateEdit#ToDateEdit::down-arrow {\n"
"    width: 0;\n"
"    height: 0;\n"
"    border-left: 6px solid transparent;\n"
"    border-right: 6px solid transparent;\n"
"    border-top: 8px solid #adadad;\n"
"    margin-right: 8px;\n"
"}\n"
"\n"
"QDateEdit#FromDateEdit:focus, QDateEdit#ToDateEdit:focus {\n"
"    background-color: #363636;\n"
"    border: 1px solid #5d5d5d;\n"
"    outline: none;\n"
"}\n"
"\n"
"QDateEdit QAbstractItemView {\n"
"    background-color: #363636;\n"
"    color: white;\n"
"    border: 1px solid"
                        " #4d4d4d;\n"
"    border-radius: 8px;\n"
"    selection-background-color: #4d4d4d;\n"
"}\n"
"\n"
"/* Main Menu Button */\n"
"QPushButton#MainMenuButton {\n"
"    background-color: black;\n"
"    color: white;\n"
"    border: 2px solid white;\n"
"    border-radius: 20px;\n"
"    padding: 10px 20px;\n"
"    font-weight: bold;\n"
"    font-size: 14px;\n"
"    min-width: 84px;\n"
"    max-height: 40px;\n"
"    margin: 12px 16px;\n"
"}\n"
"\n"
"QPushButton#MainMenuButton:hover {\n"
"    background-color: white;\n"
"    color: black;\n"
"    border: 2px solid black;\n"
"}\n"
"\n"
"QPushButton#MainMenuButton:pressed {\n"
"    background-color: #f0f0f0;\n"
"    color: black;\n"
"    border: 2px solid #333333;\n"
"}\n"
"\n"
"/* Order Details Form Labels */\n"
"QLabel#OrderIdTitleLabel, QLabel#CustomerTitleLabel, QLabel#DateTitleLabel,\n"
"QLabel#StatusTitleLabel, QLabel#TotalTitleLabel, QLabel#DeliveryTitleLabel, \n"
"QLabel#ItemsTitleLabel {\n"
"    color: #adadad;\n"
"    font-size: 14px;\n"
"    font-weight: normal;"
                        "\n"
"    min-width: 120px;\n"
"}\n"
"\n"
"QLabel#OrderIdValueLabel, QLabel#CustomerValueLabel, QLabel#DateValueLabel,\n"
"QLabel#StatusValueLabel, QLabel#TotalValueLabel, QLabel#DeliveryValueLabel,\n"
"QLabel#ItemsValueLabel {\n"
"    color: white;\n"
"    font-size: 14px;\n"
"    font-weight: normal;\n"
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
"/* QTableWidget - Fixed and Improved Styling */\n"
"QTableWidget {\n"
"    background-color: #1a1a1a;\n"
"    border: 1px solid #4d4d4d;\n"
"    border-radius: 12px;\n"
"    gridline-color: #4d4d4d;\n"
"    color: white;\n"
"    selection-background-color: #363636;\n"
"    selection-color: white;\n"
"    outline: none;\n"
"    margin: 16px;\n"
"    font-size: 14px;\n"
"    alternate-background-color: #1f1f1f;\n"
"}\n"
"\n"
"QTableWidget::item {\n"
"    padding: 12px 8px;\n"
"    border: none;\n"
"    border-bo"
                        "ttom: 1px solid #4d4d4d;\n"
"    color: #adadad;\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QTableWidget::item:selected {\n"
"    background-color: #363636;\n"
"    color: white;\n"
"}\n"
"\n"
"QTableWidget::item:hover {\n"
"    background-color: #2d2d2d;\n"
"    color: white;\n"
"}\n"
"\n"
"/* First column styling (Order ID, Item names) */\n"
"QTableWidget::item:first-child {\n"
"    color: white;\n"
"    font-weight: 500;\n"
"}\n"
"\n"
"/* Header styling */\n"
"QHeaderView {\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #2d2d2d;\n"
"    color: white;\n"
"    padding: 12px 16px;\n"
"    border: none;\n"
"    border-bottom: 1px solid #4d4d4d;\n"
"    border-right: 1px solid #4d4d4d;\n"
"    font-weight: 500;\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"QHeaderView::section:first {\n"
"    border-top-left-radius: 12px;\n"
"}\n"
"\n"
"QHeaderView::section:last {\n"
"    border-top-right-radius: 12px;\n"
"    border-right: none;\n"
"}\n"
"\n"
"QHeader"
                        "View::section:hover {\n"
"    background-color: #3d3d3d;\n"
"}\n"
"\n"
"QHeaderView::section:pressed {\n"
"    background-color: #4d4d4d;\n"
"}\n"
"\n"
"/* Scrollbar styling */\n"
"QScrollBar:vertical {\n"
"    background-color: #2d2d2d;\n"
"    width: 12px;\n"
"    border-radius: 6px;\n"
"    margin: 0px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background-color: #4d4d4d;\n"
"    border-radius: 6px;\n"
"    min-height: 20px;\n"
"    margin: 2px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover {\n"
"    background-color: #5d5d5d;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:pressed {\n"
"    background-color: #6d6d6d;\n"
"}\n"
"\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {\n"
"    border: none;\n"
"    background: none;\n"
"    height: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}\n"
"\n"
"QScrollBar:horizontal {\n"
"    background-color: #2d2d2d;\n"
"    height: 12px;\n"
"    border-radius: 6px;\n"
"    margi"
                        "n: 0px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
"    background-color: #4d4d4d;\n"
"    border-radius: 6px;\n"
"    min-width: 20px;\n"
"    margin: 2px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal:hover {\n"
"    background-color: #5d5d5d;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal:pressed {\n"
"    background-color: #6d6d6d;\n"
"}\n"
"\n"
"QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {\n"
"    border: none;\n"
"    background: none;\n"
"    width: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"/* Corner styling for QTableWidget */\n"
"QTableWidget QTableCornerButton::section {\n"
"    background-color: #2d2d2d;\n"
"    border: none;\n"
"    border-bottom: 1px solid #4d4d4d;\n"
"    border-right: 1px solid #4d4d4d;\n"
"}\n"
"\n"
"/* Container Widgets */\n"
"QWidget#ContentWidget, QWidget#OrderDetailsWidget {\n"
"    background-color: transparent;\n"
"}\n"
"\n"
"/* Form Layout styling */\n"
"QFormL"
                        "ayout {\n"
"    spacing: 20px;\n"
"}\n"
"\n"
"/* Calendar Widget (for DateEdit popup) */\n"
"QCalendarWidget {\n"
"    background-color: #363636;\n"
"    color: white;\n"
"    border: 1px solid #4d4d4d;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QCalendarWidget QTableView {\n"
"    background-color: #363636;\n"
"    color: white;\n"
"    selection-background-color: #4d4d4d;\n"
"}\n"
"\n"
"QCalendarWidget QWidget#qt_calendar_navigationbar {\n"
"    background-color: #2d2d2d;\n"
"    border-bottom: 1px solid #4d4d4d;\n"
"}\n"
"\n"
"QCalendarWidget QToolButton {\n"
"    background-color: #2d2d2d;\n"
"    color: white;\n"
"    border: none;\n"
"    padding: 5px;\n"
"}\n"
"\n"
"QCalendarWidget QToolButton:hover {\n"
"    background-color: #4d4d4d;\n"
"}\n"
"\n"
"QCalendarWidget QSpinBox {\n"
"    background-color: #363636;\n"
"    color: white;\n"
"    border: 1px solid #4d4d4d;\n"
"    border-radius: 4px;\n"
"    padding: 2px;\n"
"}\n"
"\n"
"/* Focus styling */\n"
"QWidget:focus {\n"
"    outline: none;\n"
"}\n"
"")
        self.CentralWidget = QWidget(OrdersWindow)
        self.CentralWidget.setObjectName(u"CentralWidget")
        self.MainLayout = QVBoxLayout(self.CentralWidget)
        self.MainLayout.setSpacing(0)
        self.MainLayout.setObjectName(u"MainLayout")
        self.MainLayout.setContentsMargins(0, 0, 0, 0)
        self.HeaderLayout = QHBoxLayout()
        self.HeaderLayout.setObjectName(u"HeaderLayout")
        self.HeaderLayout.setContentsMargins(40, 12, 40, 12)
        self.LogoLabel = QLabel(self.CentralWidget)
        self.LogoLabel.setObjectName(u"LogoLabel")
        self.LogoLabel.setMinimumSize(QSize(16, 16))
        self.LogoLabel.setMaximumSize(QSize(16, 16))
        self.LogoLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.HeaderLayout.addWidget(self.LogoLabel)

        self.TitleLabel = QLabel(self.CentralWidget)
        self.TitleLabel.setObjectName(u"TitleLabel")

        self.HeaderLayout.addWidget(self.TitleLabel)

        self.HeaderSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.HeaderLayout.addItem(self.HeaderSpacer)

        self.ProfileLabel = QLabel(self.CentralWidget)
        self.ProfileLabel.setObjectName(u"ProfileLabel")
        self.ProfileLabel.setMinimumSize(QSize(40, 40))
        self.ProfileLabel.setMaximumSize(QSize(40, 40))
        self.ProfileLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.HeaderLayout.addWidget(self.ProfileLabel)


        self.MainLayout.addLayout(self.HeaderLayout)

        self.ContentLayout = QHBoxLayout()
        self.ContentLayout.setSpacing(4)
        self.ContentLayout.setObjectName(u"ContentLayout")
        self.ContentLayout.setContentsMargins(24, 20, 24, 20)
        self.SidebarLayout = QVBoxLayout()
        self.SidebarLayout.setObjectName(u"SidebarLayout")
        self.OrdersLabel = QLabel(self.CentralWidget)
        self.OrdersLabel.setObjectName(u"OrdersLabel")

        self.SidebarLayout.addWidget(self.OrdersLabel)

        self.SearchLayout = QHBoxLayout()
        self.SearchLayout.setSpacing(0)
        self.SearchLayout.setObjectName(u"SearchLayout")
        self.SearchLayout.setContentsMargins(0, 0, 0, 0)
        self.SearchIcon = QLabel(self.CentralWidget)
        self.SearchIcon.setObjectName(u"SearchIcon")
        self.SearchIcon.setMinimumSize(QSize(48, 48))
        self.SearchIcon.setMaximumSize(QSize(48, 48))
        self.SearchIcon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.SearchLayout.addWidget(self.SearchIcon)

        self.SearchInput = QLineEdit(self.CentralWidget)
        self.SearchInput.setObjectName(u"SearchInput")

        self.SearchLayout.addWidget(self.SearchInput)


        self.SidebarLayout.addLayout(self.SearchLayout)

        self.CustomerSearchInput = QLineEdit(self.CentralWidget)
        self.CustomerSearchInput.setObjectName(u"CustomerSearchInput")

        self.SidebarLayout.addWidget(self.CustomerSearchInput)

        self.StatusComboBox = QComboBox(self.CentralWidget)
        self.StatusComboBox.addItem("")
        self.StatusComboBox.addItem("")
        self.StatusComboBox.addItem("")
        self.StatusComboBox.addItem("")
        self.StatusComboBox.addItem("")
        self.StatusComboBox.setObjectName(u"StatusComboBox")
        self.StatusComboBox.setPlaceholderText(u"")
        self.StatusComboBox.setFrame(False)

        self.SidebarLayout.addWidget(self.StatusComboBox)

        self.FromDateLabel = QLabel(self.CentralWidget)
        self.FromDateLabel.setObjectName(u"FromDateLabel")

        self.SidebarLayout.addWidget(self.FromDateLabel)

        self.FromDateEdit = QDateEdit(self.CentralWidget)
        self.FromDateEdit.setObjectName(u"FromDateEdit")
        self.FromDateEdit.setCalendarPopup(True)

        self.SidebarLayout.addWidget(self.FromDateEdit)

        self.ToDateLabel = QLabel(self.CentralWidget)
        self.ToDateLabel.setObjectName(u"ToDateLabel")

        self.SidebarLayout.addWidget(self.ToDateLabel)

        self.ToDateEdit = QDateEdit(self.CentralWidget)
        self.ToDateEdit.setObjectName(u"ToDateEdit")
        self.ToDateEdit.setCalendarPopup(True)
        self.ToDateEdit.setDate(QDate(2025, 1, 1))

        self.SidebarLayout.addWidget(self.ToDateEdit)

        self.SidebarSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.SidebarLayout.addItem(self.SidebarSpacer)

        self.MainMenuButton = QPushButton(self.CentralWidget)
        self.MainMenuButton.setObjectName(u"MainMenuButton")

        self.SidebarLayout.addWidget(self.MainMenuButton)


        self.ContentLayout.addLayout(self.SidebarLayout)

        self.ScrollArea = QScrollArea(self.CentralWidget)
        self.ScrollArea.setObjectName(u"ScrollArea")
        self.ScrollArea.setWidgetResizable(True)
        self.ScrollAreaWidgetContents = QWidget()
        self.ScrollAreaWidgetContents.setObjectName(u"ScrollAreaWidgetContents")
        self.ScrollAreaWidgetContents.setGeometry(QRect(0, -150, 1016, 950))
        self.MainContentLayout = QVBoxLayout(self.ScrollAreaWidgetContents)
        self.MainContentLayout.setObjectName(u"MainContentLayout")
        self.MainContentLayout.setContentsMargins(20, 0, 20, 20)
        self.AllOrdersLabel = QLabel(self.ScrollAreaWidgetContents)
        self.AllOrdersLabel.setObjectName(u"AllOrdersLabel")

        self.MainContentLayout.addWidget(self.AllOrdersLabel)

        self.OrdersTable = QTableWidget(self.ScrollAreaWidgetContents)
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
        if (self.OrdersTable.rowCount() < 2):
            self.OrdersTable.setRowCount(2)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.OrdersTable.setVerticalHeaderItem(0, __qtablewidgetitem5)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.OrdersTable.setVerticalHeaderItem(1, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.OrdersTable.setItem(0, 0, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.OrdersTable.setItem(0, 1, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.OrdersTable.setItem(0, 2, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.OrdersTable.setItem(0, 3, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.OrdersTable.setItem(0, 4, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.OrdersTable.setItem(1, 0, __qtablewidgetitem12)
        self.OrdersTable.setObjectName(u"OrdersTable")
        self.OrdersTable.setMinimumSize(QSize(0, 300))
        self.OrdersTable.setAlternatingRowColors(False)
        self.OrdersTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.OrdersTable.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.OrdersTable.setShowGrid(False)
        self.OrdersTable.setSortingEnabled(True)
        self.OrdersTable.horizontalHeader().setVisible(True)
        self.OrdersTable.horizontalHeader().setDefaultSectionSize(180)
        self.OrdersTable.horizontalHeader().setStretchLastSection(True)
        self.OrdersTable.verticalHeader().setVisible(False)
        self.OrdersTable.verticalHeader().setStretchLastSection(True)

        self.MainContentLayout.addWidget(self.OrdersTable)

        self.OrderDetailsLabel = QLabel(self.ScrollAreaWidgetContents)
        self.OrderDetailsLabel.setObjectName(u"OrderDetailsLabel")

        self.MainContentLayout.addWidget(self.OrderDetailsLabel)

        self.OrderDetailsLayout = QFormLayout()
        self.OrderDetailsLayout.setObjectName(u"OrderDetailsLayout")
        self.OrderDetailsLayout.setVerticalSpacing(20)
        self.OrderDetailsLayout.setContentsMargins(16, -1, 16, -1)
        self.OrderIdTitleLabel = QLabel(self.ScrollAreaWidgetContents)
        self.OrderIdTitleLabel.setObjectName(u"OrderIdTitleLabel")

        self.OrderDetailsLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.OrderIdTitleLabel)

        self.OrderIdValueLabel = QLabel(self.ScrollAreaWidgetContents)
        self.OrderIdValueLabel.setObjectName(u"OrderIdValueLabel")

        self.OrderDetailsLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.OrderIdValueLabel)

        self.CustomerTitleLabel = QLabel(self.ScrollAreaWidgetContents)
        self.CustomerTitleLabel.setObjectName(u"CustomerTitleLabel")

        self.OrderDetailsLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.CustomerTitleLabel)

        self.CustomerValueLabel = QLabel(self.ScrollAreaWidgetContents)
        self.CustomerValueLabel.setObjectName(u"CustomerValueLabel")

        self.OrderDetailsLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.CustomerValueLabel)

        self.DateTitleLabel = QLabel(self.ScrollAreaWidgetContents)
        self.DateTitleLabel.setObjectName(u"DateTitleLabel")

        self.OrderDetailsLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.DateTitleLabel)

        self.DateValueLabel = QLabel(self.ScrollAreaWidgetContents)
        self.DateValueLabel.setObjectName(u"DateValueLabel")

        self.OrderDetailsLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.DateValueLabel)

        self.StatusTitleLabel = QLabel(self.ScrollAreaWidgetContents)
        self.StatusTitleLabel.setObjectName(u"StatusTitleLabel")

        self.OrderDetailsLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.StatusTitleLabel)

        self.StatusValueLabel = QLabel(self.ScrollAreaWidgetContents)
        self.StatusValueLabel.setObjectName(u"StatusValueLabel")

        self.OrderDetailsLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.StatusValueLabel)

        self.TotalTitleLabel = QLabel(self.ScrollAreaWidgetContents)
        self.TotalTitleLabel.setObjectName(u"TotalTitleLabel")

        self.OrderDetailsLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.TotalTitleLabel)

        self.TotalValueLabel = QLabel(self.ScrollAreaWidgetContents)
        self.TotalValueLabel.setObjectName(u"TotalValueLabel")

        self.OrderDetailsLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.TotalValueLabel)

        self.DeliveryTitleLabel = QLabel(self.ScrollAreaWidgetContents)
        self.DeliveryTitleLabel.setObjectName(u"DeliveryTitleLabel")

        self.OrderDetailsLayout.setWidget(5, QFormLayout.ItemRole.LabelRole, self.DeliveryTitleLabel)

        self.DeliveryValueLabel = QLabel(self.ScrollAreaWidgetContents)
        self.DeliveryValueLabel.setObjectName(u"DeliveryValueLabel")

        self.OrderDetailsLayout.setWidget(5, QFormLayout.ItemRole.FieldRole, self.DeliveryValueLabel)

        self.ItemsTitleLabel = QLabel(self.ScrollAreaWidgetContents)
        self.ItemsTitleLabel.setObjectName(u"ItemsTitleLabel")

        self.OrderDetailsLayout.setWidget(6, QFormLayout.ItemRole.LabelRole, self.ItemsTitleLabel)

        self.ItemsValueLabel = QLabel(self.ScrollAreaWidgetContents)
        self.ItemsValueLabel.setObjectName(u"ItemsValueLabel")

        self.OrderDetailsLayout.setWidget(6, QFormLayout.ItemRole.FieldRole, self.ItemsValueLabel)


        self.MainContentLayout.addLayout(self.OrderDetailsLayout)

        self.OrderItemsTable = QTableWidget(self.ScrollAreaWidgetContents)
        if (self.OrderItemsTable.columnCount() < 4):
            self.OrderItemsTable.setColumnCount(4)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.OrderItemsTable.setHorizontalHeaderItem(0, __qtablewidgetitem13)
        __qtablewidgetitem14 = QTableWidgetItem()
        self.OrderItemsTable.setHorizontalHeaderItem(1, __qtablewidgetitem14)
        __qtablewidgetitem15 = QTableWidgetItem()
        self.OrderItemsTable.setHorizontalHeaderItem(2, __qtablewidgetitem15)
        __qtablewidgetitem16 = QTableWidgetItem()
        self.OrderItemsTable.setHorizontalHeaderItem(3, __qtablewidgetitem16)
        if (self.OrderItemsTable.rowCount() < 2):
            self.OrderItemsTable.setRowCount(2)
        __qtablewidgetitem17 = QTableWidgetItem()
        self.OrderItemsTable.setVerticalHeaderItem(0, __qtablewidgetitem17)
        __qtablewidgetitem18 = QTableWidgetItem()
        self.OrderItemsTable.setVerticalHeaderItem(1, __qtablewidgetitem18)
        __qtablewidgetitem19 = QTableWidgetItem()
        self.OrderItemsTable.setItem(0, 0, __qtablewidgetitem19)
        __qtablewidgetitem20 = QTableWidgetItem()
        self.OrderItemsTable.setItem(0, 1, __qtablewidgetitem20)
        __qtablewidgetitem21 = QTableWidgetItem()
        self.OrderItemsTable.setItem(0, 2, __qtablewidgetitem21)
        __qtablewidgetitem22 = QTableWidgetItem()
        self.OrderItemsTable.setItem(0, 3, __qtablewidgetitem22)
        __qtablewidgetitem23 = QTableWidgetItem()
        self.OrderItemsTable.setItem(1, 0, __qtablewidgetitem23)
        __qtablewidgetitem24 = QTableWidgetItem()
        self.OrderItemsTable.setItem(1, 1, __qtablewidgetitem24)
        __qtablewidgetitem25 = QTableWidgetItem()
        self.OrderItemsTable.setItem(1, 2, __qtablewidgetitem25)
        __qtablewidgetitem26 = QTableWidgetItem()
        self.OrderItemsTable.setItem(1, 3, __qtablewidgetitem26)
        self.OrderItemsTable.setObjectName(u"OrderItemsTable")
        self.OrderItemsTable.setMinimumSize(QSize(0, 200))
        self.OrderItemsTable.setAlternatingRowColors(False)
        self.OrderItemsTable.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.OrderItemsTable.setHorizontalScrollMode(QAbstractItemView.ScrollMode.ScrollPerPixel)
        self.OrderItemsTable.setShowGrid(False)
        self.OrderItemsTable.setSortingEnabled(False)
        self.OrderItemsTable.horizontalHeader().setVisible(True)
        self.OrderItemsTable.horizontalHeader().setDefaultSectionSize(180)
        self.OrderItemsTable.horizontalHeader().setStretchLastSection(True)
        self.OrderItemsTable.verticalHeader().setVisible(False)
        self.OrderItemsTable.verticalHeader().setStretchLastSection(True)

        self.MainContentLayout.addWidget(self.OrderItemsTable)

        self.VerticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.MainContentLayout.addItem(self.VerticalSpacer)

        self.ScrollArea.setWidget(self.ScrollAreaWidgetContents)

        self.ContentLayout.addWidget(self.ScrollArea)


        self.MainLayout.addLayout(self.ContentLayout)

        OrdersWindow.setCentralWidget(self.CentralWidget)

        self.retranslateUi(OrdersWindow)

        QMetaObject.connectSlotsByName(OrdersWindow)
    # setupUi

    def retranslateUi(self, OrdersWindow):
        OrdersWindow.setWindowTitle(QCoreApplication.translate("OrdersWindow", u"Orders - Tailor Shop", None))
        self.LogoLabel.setText(QCoreApplication.translate("OrdersWindow", u"\u25ca", None))
        self.TitleLabel.setText(QCoreApplication.translate("OrdersWindow", u"Tailor Shop", None))
        self.ProfileLabel.setText("")
        self.OrdersLabel.setText(QCoreApplication.translate("OrdersWindow", u"Orders", None))
        self.SearchIcon.setText(QCoreApplication.translate("OrdersWindow", u"\ud83d\udd0d", None))
        self.SearchInput.setPlaceholderText(QCoreApplication.translate("OrdersWindow", u"Search orders", None))
        self.CustomerSearchInput.setPlaceholderText(QCoreApplication.translate("OrdersWindow", u"Search Customer (Code/Phone)", None))
        self.StatusComboBox.setItemText(0, QCoreApplication.translate("OrdersWindow", u"All", None))
        self.StatusComboBox.setItemText(1, QCoreApplication.translate("OrdersWindow", u"Completed", None))
        self.StatusComboBox.setItemText(2, QCoreApplication.translate("OrdersWindow", u"Processing", None))
        self.StatusComboBox.setItemText(3, QCoreApplication.translate("OrdersWindow", u"Not Started", None))
        self.StatusComboBox.setItemText(4, QCoreApplication.translate("OrdersWindow", u"Shipped", None))

        self.StatusComboBox.setCurrentText(QCoreApplication.translate("OrdersWindow", u"All", None))
        self.FromDateLabel.setText(QCoreApplication.translate("OrdersWindow", u"From Date", None))
        self.ToDateLabel.setText(QCoreApplication.translate("OrdersWindow", u"To Date", None))
        self.MainMenuButton.setText(QCoreApplication.translate("OrdersWindow", u"Main Menu", None))
        self.AllOrdersLabel.setText(QCoreApplication.translate("OrdersWindow", u"All Orders", None))
        ___qtablewidgetitem = self.OrdersTable.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("OrdersWindow", u"Order ID", None));
        ___qtablewidgetitem1 = self.OrdersTable.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("OrdersWindow", u"Customer", None));
        ___qtablewidgetitem2 = self.OrdersTable.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("OrdersWindow", u"Date", None));
        ___qtablewidgetitem3 = self.OrdersTable.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("OrdersWindow", u"Status", None));
        ___qtablewidgetitem4 = self.OrdersTable.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("OrdersWindow", u"Total", None));
        ___qtablewidgetitem5 = self.OrdersTable.verticalHeaderItem(0)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("OrdersWindow", u"New Row", None));

        __sortingEnabled = self.OrdersTable.isSortingEnabled()
        self.OrdersTable.setSortingEnabled(False)
        ___qtablewidgetitem6 = self.OrdersTable.item(0, 0)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("OrdersWindow", u"1234", None));
        ___qtablewidgetitem7 = self.OrdersTable.item(0, 1)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("OrdersWindow", u"Owen Harper", None));
        ___qtablewidgetitem8 = self.OrdersTable.item(0, 2)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("OrdersWindow", u"2024-01-15", None));
        ___qtablewidgetitem9 = self.OrdersTable.item(0, 3)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("OrdersWindow", u"Completed", None));
        ___qtablewidgetitem10 = self.OrdersTable.item(0, 4)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("OrdersWindow", u"250", None));
        self.OrdersTable.setSortingEnabled(__sortingEnabled)

        self.OrderDetailsLabel.setText(QCoreApplication.translate("OrdersWindow", u"Order Details", None))
        self.OrderIdTitleLabel.setText(QCoreApplication.translate("OrdersWindow", u"Order ID", None))
        self.OrderIdValueLabel.setText(QCoreApplication.translate("OrdersWindow", u"#12345", None))
        self.CustomerTitleLabel.setText(QCoreApplication.translate("OrdersWindow", u"Customer", None))
        self.CustomerValueLabel.setText(QCoreApplication.translate("OrdersWindow", u"Owen Harper", None))
        self.DateTitleLabel.setText(QCoreApplication.translate("OrdersWindow", u"Date", None))
        self.DateValueLabel.setText(QCoreApplication.translate("OrdersWindow", u"2024-01-15", None))
        self.StatusTitleLabel.setText(QCoreApplication.translate("OrdersWindow", u"Status", None))
        self.StatusValueLabel.setText(QCoreApplication.translate("OrdersWindow", u"Completed", None))
        self.TotalTitleLabel.setText(QCoreApplication.translate("OrdersWindow", u"Total", None))
        self.TotalValueLabel.setText(QCoreApplication.translate("OrdersWindow", u"$250", None))
        self.DeliveryTitleLabel.setText(QCoreApplication.translate("OrdersWindow", u"Estimated Delivery", None))
        self.DeliveryValueLabel.setText(QCoreApplication.translate("OrdersWindow", u"2024-01-20", None))
        self.ItemsTitleLabel.setText(QCoreApplication.translate("OrdersWindow", u"Items", None))
        self.ItemsValueLabel.setText(QCoreApplication.translate("OrdersWindow", u"3", None))
        ___qtablewidgetitem11 = self.OrderItemsTable.horizontalHeaderItem(0)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("OrdersWindow", u"Item", None));
        ___qtablewidgetitem12 = self.OrderItemsTable.horizontalHeaderItem(1)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("OrdersWindow", u"Quantity", None));
        ___qtablewidgetitem13 = self.OrderItemsTable.horizontalHeaderItem(2)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("OrdersWindow", u"Cost", None));
        ___qtablewidgetitem14 = self.OrderItemsTable.horizontalHeaderItem(3)
        ___qtablewidgetitem14.setText(QCoreApplication.translate("OrdersWindow", u"Status", None));
        ___qtablewidgetitem15 = self.OrderItemsTable.verticalHeaderItem(0)
        ___qtablewidgetitem15.setText(QCoreApplication.translate("OrdersWindow", u"0", None));
        ___qtablewidgetitem16 = self.OrderItemsTable.verticalHeaderItem(1)
        ___qtablewidgetitem16.setText(QCoreApplication.translate("OrdersWindow", u"1", None));

        __sortingEnabled1 = self.OrderItemsTable.isSortingEnabled()
        self.OrderItemsTable.setSortingEnabled(False)
        ___qtablewidgetitem17 = self.OrderItemsTable.item(0, 0)
        ___qtablewidgetitem17.setText(QCoreApplication.translate("OrdersWindow", u"Jacket", None));
        ___qtablewidgetitem18 = self.OrderItemsTable.item(0, 1)
        ___qtablewidgetitem18.setText(QCoreApplication.translate("OrdersWindow", u"1", None));
        ___qtablewidgetitem19 = self.OrderItemsTable.item(0, 2)
        ___qtablewidgetitem19.setText(QCoreApplication.translate("OrdersWindow", u"250", None));
        ___qtablewidgetitem20 = self.OrderItemsTable.item(0, 3)
        ___qtablewidgetitem20.setText(QCoreApplication.translate("OrdersWindow", u"Completed", None));
        ___qtablewidgetitem21 = self.OrderItemsTable.item(1, 0)
        ___qtablewidgetitem21.setText(QCoreApplication.translate("OrdersWindow", u"Pants", None));
        ___qtablewidgetitem22 = self.OrderItemsTable.item(1, 1)
        ___qtablewidgetitem22.setText(QCoreApplication.translate("OrdersWindow", u"2", None));
        ___qtablewidgetitem23 = self.OrderItemsTable.item(1, 2)
        ___qtablewidgetitem23.setText(QCoreApplication.translate("OrdersWindow", u"0", None));
        ___qtablewidgetitem24 = self.OrderItemsTable.item(1, 3)
        ___qtablewidgetitem24.setText(QCoreApplication.translate("OrdersWindow", u"Not Started", None));
        self.OrderItemsTable.setSortingEnabled(__sortingEnabled1)

    # retranslateUi

