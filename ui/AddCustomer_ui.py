# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'AddCustomer.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QScrollArea, QSizePolicy, QSpacerItem,
    QTextEdit, QVBoxLayout, QWidget)

class Ui_AddCustomerWindow(object):
    def setupUi(self, AddCustomerWindow):
        if not AddCustomerWindow.objectName():
            AddCustomerWindow.setObjectName(u"AddCustomerWindow")
        AddCustomerWindow.setProperty(u"modal", False)
        AddCustomerWindow.resize(1198, 814)
        AddCustomerWindow.setMinimumSize(QSize(1198, 0))
        AddCustomerWindow.setStyleSheet(u"/* Main Application Styles */\n"
"QDialog {\n"
"    background-color: #1a1a1a;\n"
"    color: white;\n"
"    font-family: \"Spline Sans\", \"Noto Sans\", sans-serif;\n"
"\n"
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
"/* Page Title */\n"
"QLabel#PageTitleLabel {\n"
"    font-size: 32px;\n"
"    font-weight: bold;\n"
"    color: white;\n"
"    padding: 16px;\n"
"    margin-bottom: 12px;\n"
"}\n"
"\n"
"/* Section Headers */\n"
"QLabel#MeasurementsLabel {\n"
"    font-size: 18px;\n"
"    font-weight: bold;\n"
"    color: white;\n"
"    padding: 16px 0px"
                        " 8px 0px;\n"
"    margin-top: 16px;\n"
"}\n"
"\n"
"/* Form Labels */\n"
"QLabel#NameLabel, QLabel#PhoneLabel, QLabel#EmailLabel,\n"
"QLabel#CollarLabel, QLabel#BackLabel, QLabel#WaistLabel, QLabel#SleeveLabel,\n"
"QLabel#ShoulderLabel, QLabel#ThighLabel, QLabel#HipLabel, QLabel#BellyLabel,\n"
"QLabel#PreferencesLabel {\n"
"    font-size: 16px;\n"
"    font-weight: 500;\n"
"    color: white;\n"
"    padding-bottom: 8px;\n"
"}\n"
"\n"
"/* Form Inputs */\n"
"QLineEdit {\n"
"    background-color: #363636 !important;\n"
"    color: white !important;\n"
"    border: none !important;\n"
"    border-radius: 12px !important;\n"
"    padding: 16px !important;\n"
"    font-size: 16px !important;\n"
"    font-weight: normal !important;\n"
"    min-height: 20px !important;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    background-color: #363636 !important;\n"
"    border: none !important;\n"
"    outline: none !important;\n"
"}\n"
"\n"
"QLineEdit::placeholder {\n"
"    color: #adadad !important;\n"
"}\n"
"\n"
"/* Text Edit for P"
                        "references */\n"
"QTextEdit {\n"
"    background-color: #363636 !important;\n"
"    color: white !important;\n"
"    border: none !important;\n"
"    border-radius: 12px !important;\n"
"    padding: 16px !important;\n"
"    font-size: 16px !important;\n"
"    font-weight: normal !important;\n"
"}\n"
"\n"
"QTextEdit:focus {\n"
"    background-color: #363636 !important;\n"
"    border: none !important;\n"
"    outline: none !important;\n"
"}\n"
"\n"
"/* Save Button */\n"
"QPushButton#SaveCustomerButton,QPushButton#BackButton {\n"
" background-color: black !important;\n"
"    color: white !important;\n"
"    border: 2px solid whie;\n"
"    border-radius: 20px !important;    \n"
"    padding: 10px 20px !important;\n"
"    font-weight: bold !important;\n"
"    font-size: 14px !important;\n"
"    min-width: 84px !important;\n"
"    max-height: 40px !important;\n"
"}\n"
"QPushButton#SaveCustomerButton:hover ,\n"
"QPushButton#BackButton:hover{\n"
"    background-color: #333333 !important;\n"
"}\n"
"\n"
"QPushButton#Sa"
                        "veCustomerButton:pressed,\n"
"QPushButton#BackButton:pressed {\n"
"    background-color: #1a1a1a !important;\n"
"}\n"
"\n"
"/* Form Widget Container */\n"
"QWidget#FormWidget {\n"
"    background-color: transparent;\n"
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
"/* Container Widgets */\n"
"QWidget#NameContainer, QWidget#PhoneContainer, QWidget#EmailContainer,\n"
"QWidget#CollarContainer, QWidget"
                        "#BackContainer, QWidget#WaistContainer, QWidget#SleeveContainer,\n"
"QWidget#ShoulderContainer, QWidget#ThighContainer, QWidget#HipContainer, QWidget#BellyContainer,\n"
"QWidget#PreferencesContainer, QWidget#MeasurementsRow1, QWidget#MeasurementsRow2,\n"
"QWidget#MeasurementsRow3, QWidget#MeasurementsRow4, QWidget#ButtonContainer {\n"
"    background-color: transparent;\n"
"}\n"
"")
        self.verticalLayout = QVBoxLayout(AddCustomerWindow)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.AddCustomerCentralWidget = QWidget(AddCustomerWindow)
        self.AddCustomerCentralWidget.setObjectName(u"AddCustomerCentralWidget")
        self.CentralWidget = QVBoxLayout(self.AddCustomerCentralWidget)
        self.CentralWidget.setSpacing(0)
        self.CentralWidget.setObjectName(u"CentralWidget")
        self.CentralWidget.setContentsMargins(1, 1, 1, 1)
        self.ScrollArea = QScrollArea(self.AddCustomerCentralWidget)
        self.ScrollArea.setObjectName(u"ScrollArea")
        self.ScrollArea.setWidgetResizable(True)
        self.ScrollAreaWidgetContents = QWidget()
        self.ScrollAreaWidgetContents.setObjectName(u"ScrollAreaWidgetContents")
        self.ScrollAreaWidgetContents.setGeometry(QRect(0, -12, 1166, 1222))
        self.ContentLayout = QVBoxLayout(self.ScrollAreaWidgetContents)
        self.ContentLayout.setObjectName(u"ContentLayout")
        self.ContentLayout.setContentsMargins(160, 20, 160, 20)
        self.PageTitleLabel = QLabel(self.ScrollAreaWidgetContents)
        self.PageTitleLabel.setObjectName(u"PageTitleLabel")

        self.ContentLayout.addWidget(self.PageTitleLabel)

        self.FormLayout = QVBoxLayout()
        self.FormLayout.setSpacing(16)
        self.FormLayout.setObjectName(u"FormLayout")
        self.NameLayout = QVBoxLayout()
        self.NameLayout.setSpacing(8)
        self.NameLayout.setObjectName(u"NameLayout")
        self.NameLabel = QLabel(self.ScrollAreaWidgetContents)
        self.NameLabel.setObjectName(u"NameLabel")

        self.NameLayout.addWidget(self.NameLabel)

        self.NameInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.NameInput.setObjectName(u"NameInput")

        self.NameLayout.addWidget(self.NameInput)


        self.FormLayout.addLayout(self.NameLayout)

        self.PhoneLayout = QVBoxLayout()
        self.PhoneLayout.setSpacing(8)
        self.PhoneLayout.setObjectName(u"PhoneLayout")
        self.PhoneLabel = QLabel(self.ScrollAreaWidgetContents)
        self.PhoneLabel.setObjectName(u"PhoneLabel")

        self.PhoneLayout.addWidget(self.PhoneLabel)

        self.PhoneInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.PhoneInput.setObjectName(u"PhoneInput")

        self.PhoneLayout.addWidget(self.PhoneInput)


        self.FormLayout.addLayout(self.PhoneLayout)

        self.EmailLayout = QVBoxLayout()
        self.EmailLayout.setSpacing(8)
        self.EmailLayout.setObjectName(u"EmailLayout")
        self.EmailLabel = QLabel(self.ScrollAreaWidgetContents)
        self.EmailLabel.setObjectName(u"EmailLabel")

        self.EmailLayout.addWidget(self.EmailLabel)

        self.EmailInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.EmailInput.setObjectName(u"EmailInput")

        self.EmailLayout.addWidget(self.EmailInput)


        self.FormLayout.addLayout(self.EmailLayout)

        self.MeasurementsLabel = QLabel(self.ScrollAreaWidgetContents)
        self.MeasurementsLabel.setObjectName(u"MeasurementsLabel")

        self.FormLayout.addWidget(self.MeasurementsLabel)

        self.MeasurementsRow1Layout = QHBoxLayout()
        self.MeasurementsRow1Layout.setSpacing(16)
        self.MeasurementsRow1Layout.setObjectName(u"MeasurementsRow1Layout")
        self.CollarLayout = QVBoxLayout()
        self.CollarLayout.setSpacing(8)
        self.CollarLayout.setObjectName(u"CollarLayout")
        self.CollarLabel = QLabel(self.ScrollAreaWidgetContents)
        self.CollarLabel.setObjectName(u"CollarLabel")

        self.CollarLayout.addWidget(self.CollarLabel)

        self.CollarInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.CollarInput.setObjectName(u"CollarInput")

        self.CollarLayout.addWidget(self.CollarInput)


        self.MeasurementsRow1Layout.addLayout(self.CollarLayout)

        self.BackLayout = QVBoxLayout()
        self.BackLayout.setSpacing(8)
        self.BackLayout.setObjectName(u"BackLayout")
        self.BackLabel = QLabel(self.ScrollAreaWidgetContents)
        self.BackLabel.setObjectName(u"BackLabel")

        self.BackLayout.addWidget(self.BackLabel)

        self.BackInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.BackInput.setObjectName(u"BackInput")

        self.BackLayout.addWidget(self.BackInput)


        self.MeasurementsRow1Layout.addLayout(self.BackLayout)


        self.FormLayout.addLayout(self.MeasurementsRow1Layout)

        self.MeasurementsRow2Layout = QHBoxLayout()
        self.MeasurementsRow2Layout.setSpacing(16)
        self.MeasurementsRow2Layout.setObjectName(u"MeasurementsRow2Layout")
        self.WaistLayout = QVBoxLayout()
        self.WaistLayout.setSpacing(8)
        self.WaistLayout.setObjectName(u"WaistLayout")
        self.WaistLabel = QLabel(self.ScrollAreaWidgetContents)
        self.WaistLabel.setObjectName(u"WaistLabel")

        self.WaistLayout.addWidget(self.WaistLabel)

        self.WaistInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.WaistInput.setObjectName(u"WaistInput")

        self.WaistLayout.addWidget(self.WaistInput)


        self.MeasurementsRow2Layout.addLayout(self.WaistLayout)

        self.SleeveLayout = QVBoxLayout()
        self.SleeveLayout.setSpacing(8)
        self.SleeveLayout.setObjectName(u"SleeveLayout")
        self.SleeveLabel = QLabel(self.ScrollAreaWidgetContents)
        self.SleeveLabel.setObjectName(u"SleeveLabel")

        self.SleeveLayout.addWidget(self.SleeveLabel)

        self.SleeveInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.SleeveInput.setObjectName(u"SleeveInput")

        self.SleeveLayout.addWidget(self.SleeveInput)


        self.MeasurementsRow2Layout.addLayout(self.SleeveLayout)


        self.FormLayout.addLayout(self.MeasurementsRow2Layout)

        self.MeasurementsRow3Layout = QHBoxLayout()
        self.MeasurementsRow3Layout.setSpacing(16)
        self.MeasurementsRow3Layout.setObjectName(u"MeasurementsRow3Layout")
        self.ShoulderLayout = QVBoxLayout()
        self.ShoulderLayout.setSpacing(8)
        self.ShoulderLayout.setObjectName(u"ShoulderLayout")
        self.ShoulderLabel = QLabel(self.ScrollAreaWidgetContents)
        self.ShoulderLabel.setObjectName(u"ShoulderLabel")

        self.ShoulderLayout.addWidget(self.ShoulderLabel)

        self.ShoulderInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.ShoulderInput.setObjectName(u"ShoulderInput")

        self.ShoulderLayout.addWidget(self.ShoulderInput)


        self.MeasurementsRow3Layout.addLayout(self.ShoulderLayout)

        self.ThighLayout = QVBoxLayout()
        self.ThighLayout.setSpacing(8)
        self.ThighLayout.setObjectName(u"ThighLayout")
        self.ThighLabel = QLabel(self.ScrollAreaWidgetContents)
        self.ThighLabel.setObjectName(u"ThighLabel")

        self.ThighLayout.addWidget(self.ThighLabel)

        self.ThighInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.ThighInput.setObjectName(u"ThighInput")

        self.ThighLayout.addWidget(self.ThighInput)


        self.MeasurementsRow3Layout.addLayout(self.ThighLayout)


        self.FormLayout.addLayout(self.MeasurementsRow3Layout)

        self.MeasurementsRow4Layout = QHBoxLayout()
        self.MeasurementsRow4Layout.setSpacing(16)
        self.MeasurementsRow4Layout.setObjectName(u"MeasurementsRow4Layout")
        self.HipLayout = QVBoxLayout()
        self.HipLayout.setSpacing(8)
        self.HipLayout.setObjectName(u"HipLayout")
        self.HipLabel = QLabel(self.ScrollAreaWidgetContents)
        self.HipLabel.setObjectName(u"HipLabel")

        self.HipLayout.addWidget(self.HipLabel)

        self.HipInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.HipInput.setObjectName(u"HipInput")

        self.HipLayout.addWidget(self.HipInput)


        self.MeasurementsRow4Layout.addLayout(self.HipLayout)

        self.BellyLayout = QVBoxLayout()
        self.BellyLayout.setSpacing(8)
        self.BellyLayout.setObjectName(u"BellyLayout")
        self.BellyLabel = QLabel(self.ScrollAreaWidgetContents)
        self.BellyLabel.setObjectName(u"BellyLabel")

        self.BellyLayout.addWidget(self.BellyLabel)

        self.BellyInput = QLineEdit(self.ScrollAreaWidgetContents)
        self.BellyInput.setObjectName(u"BellyInput")

        self.BellyLayout.addWidget(self.BellyInput)


        self.MeasurementsRow4Layout.addLayout(self.BellyLayout)


        self.FormLayout.addLayout(self.MeasurementsRow4Layout)

        self.PreferencesLayout = QVBoxLayout()
        self.PreferencesLayout.setSpacing(8)
        self.PreferencesLayout.setObjectName(u"PreferencesLayout")
        self.PreferencesLabel = QLabel(self.ScrollAreaWidgetContents)
        self.PreferencesLabel.setObjectName(u"PreferencesLabel")

        self.PreferencesLayout.addWidget(self.PreferencesLabel)

        self.PreferencesInput = QTextEdit(self.ScrollAreaWidgetContents)
        self.PreferencesInput.setObjectName(u"PreferencesInput")
        self.PreferencesInput.setMinimumSize(QSize(0, 144))
        self.PreferencesInput.setMaximumSize(QSize(16777215, 144))

        self.PreferencesLayout.addWidget(self.PreferencesInput)


        self.FormLayout.addLayout(self.PreferencesLayout)

        self.ButtonLayout = QHBoxLayout()
        self.ButtonLayout.setObjectName(u"ButtonLayout")
        self.BackButton = QPushButton(self.ScrollAreaWidgetContents)
        self.BackButton.setObjectName(u"BackButton")

        self.ButtonLayout.addWidget(self.BackButton)

        self.ButtonSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.ButtonLayout.addItem(self.ButtonSpacer)

        self.SaveCustomerButton = QPushButton(self.ScrollAreaWidgetContents)
        self.SaveCustomerButton.setObjectName(u"SaveCustomerButton")

        self.ButtonLayout.addWidget(self.SaveCustomerButton)


        self.FormLayout.addLayout(self.ButtonLayout)


        self.ContentLayout.addLayout(self.FormLayout)

        self.VerticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.ContentLayout.addItem(self.VerticalSpacer)

        self.ScrollArea.setWidget(self.ScrollAreaWidgetContents)

        self.CentralWidget.addWidget(self.ScrollArea)


        self.verticalLayout.addWidget(self.AddCustomerCentralWidget)


        self.retranslateUi(AddCustomerWindow)

        QMetaObject.connectSlotsByName(AddCustomerWindow)
    # setupUi

    def retranslateUi(self, AddCustomerWindow):
        AddCustomerWindow.setWindowTitle(QCoreApplication.translate("AddCustomerWindow", u"Add New Customer - Tailor Shop", None))
        self.PageTitleLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Add New Customer", None))
        self.NameLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Name", None))
        self.NameInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter customer name", None))
        self.PhoneLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Phone Number", None))
        self.PhoneInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter phone number", None))
        self.EmailLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Email", None))
        self.EmailInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter email address", None))
        self.MeasurementsLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Measurements", None))
        self.CollarLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Collar (Cm)", None))
        self.CollarInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter collar size", None))
        self.BackLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Back (Cm)", None))
        self.BackInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter back length", None))
        self.WaistLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Waist (Cm)", None))
        self.WaistInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter waist size", None))
        self.SleeveLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Sleeve (Cm)", None))
        self.SleeveInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter sleeve length", None))
        self.ShoulderLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Shoulder (Cm)", None))
        self.ShoulderInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter shoulder width", None))
        self.ThighLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Thigh (Cm)", None))
        self.ThighInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter thigh circumference", None))
        self.HipLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Hip (inches)", None))
        self.HipInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter hip circumference", None))
        self.BellyLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Belly (inches)", None))
        self.BellyInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter belly circumference", None))
        self.PreferencesLabel.setText(QCoreApplication.translate("AddCustomerWindow", u"Personal Preferences", None))
        self.PreferencesInput.setPlaceholderText(QCoreApplication.translate("AddCustomerWindow", u"Enter any specific style preferences or notes", None))
        self.BackButton.setText(QCoreApplication.translate("AddCustomerWindow", u"Back", None))
        self.SaveCustomerButton.setText(QCoreApplication.translate("AddCustomerWindow", u"Save Customer", None))
    # retranslateUi

