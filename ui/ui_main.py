# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDateEdit, QFrame,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QPushButton, QSizePolicy, QTabWidget, QTableWidget,
    QTableWidgetItem, QTextEdit, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1400, 900)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabWidget.setGeometry(QRect(20, 20, 1360, 840))
        self.tabWidget.setStyleSheet(u"QTabWidget::pane {\n"
"    border: 2px solid #8B5A2B;\n"
"    border-radius: 10px;\n"
"    background-color: #FFFDF8;\n"
"    top: -1px;\n"
"}\n"
"\n"
"QTabBar::tab {\n"
"    background-color: #F7F1E8;\n"
"    color: #3B2415;\n"
"    border: 1px solid #B08A63;\n"
"    border-bottom: none;\n"
"    border-top-left-radius: 8px;\n"
"    border-top-right-radius: 8px;\n"
"    padding: 10px 24px;\n"
"    min-width: 130px;\n"
"    font-size: 14px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QTabBar::tab:selected {\n"
"    background-color: #6B3F1D;\n"
"    color: white;\n"
"}\n"
"\n"
"QTabBar::tab:hover {\n"
"    background-color: #E8D8C3;\n"
"}")
        self.tab_main = QWidget()
        self.tab_main.setObjectName(u"tab_main")
        self.today = QFrame(self.tab_main)
        self.today.setObjectName(u"today")
        self.today.setGeometry(QRect(20, 20, 620, 500))
        self.today.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 15px;\n"
"}")
        self.today.setFrameShape(QFrame.Shape.StyledPanel)
        self.today.setFrameShadow(QFrame.Shadow.Raised)
        self.today_2 = QLabel(self.today)
        self.today_2.setObjectName(u"today_2")
        self.today_2.setGeometry(QRect(20, 20, 180, 40))
        self.today_2.setStyleSheet(u"background-color: #8B5A2B;\n"
"color: white;\n"
"border-radius: 10px;\n"
"padding-left: 10px;\n"
"font-size: 14pt;\n"
"font-weight: bold;")
        self.today_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.av = QLabel(self.today)
        self.av.setObjectName(u"av")
        self.av.setGeometry(QRect(20, 80, 250, 160))
        font = QFont()
        font.setPointSize(12)
        font.setBold(True)
        self.av.setFont(font)
        self.av.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D7B899;\n"
"    border-radius: 12px;\n"
"}")
        self.av.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.checki = QLabel(self.today)
        self.checki.setObjectName(u"checki")
        self.checki.setGeometry(QRect(320, 80, 250, 160))
        self.checki.setFont(font)
        self.checki.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D7B899;\n"
"    border-radius: 12px;\n"
"}")
        self.checki.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.checko = QLabel(self.today)
        self.checko.setObjectName(u"checko")
        self.checko.setGeometry(QRect(320, 280, 250, 160))
        self.checko.setFont(font)
        self.checko.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D7B899;\n"
"    border-radius: 12px;\n"
"}")
        self.checko.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.upgr = QLabel(self.today)
        self.upgr.setObjectName(u"upgr")
        self.upgr.setGeometry(QRect(20, 280, 250, 160))
        self.upgr.setFont(font)
        self.upgr.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D7B899;\n"
"    border-radius: 12px;\n"
"}")
        self.upgr.setAlignment(Qt.AlignmentFlag.AlignHCenter|Qt.AlignmentFlag.AlignTop)
        self.label = QLabel(self.today)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(105, 150, 80, 40))
        self.label.setStyleSheet(u"color: #8B5A2B;;")
        self.label.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.label_2 = QLabel(self.today)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(405, 150, 80, 40))
        self.label_2.setStyleSheet(u"color: #2E86DE;")
        self.label_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_3 = QLabel(self.today)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(105, 350, 80, 40))
        self.label_3.setStyleSheet(u"color: #D4A017;")
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_4 = QLabel(self.today)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setGeometry(QRect(405, 350, 80, 40))
        self.label_4.setStyleSheet(u"color: #E67E22;")
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.frame_2 = QFrame(self.tab_main)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setGeometry(QRect(660, 20, 680, 500))
        self.frame_2.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 15px;\n"
"}")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.situation = QLabel(self.frame_2)
        self.situation.setObjectName(u"situation")
        self.situation.setGeometry(QRect(20, 15, 180, 40))
        self.situation.setStyleSheet(u"background-color: #8B5A2B;\n"
"color: white;\n"
"border-radius: 10px;\n"
"padding-left: 10px;\n"
"font-size: 14pt;\n"
"font-weight: bold;")
        self.situation.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.rooms = QLabel(self.frame_2)
        self.rooms.setObjectName(u"rooms")
        self.rooms.setGeometry(QRect(360, 290, 290, 90))
        self.rooms.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.ooo = QLabel(self.frame_2)
        self.ooo.setObjectName(u"ooo")
        self.ooo.setGeometry(QRect(30, 70, 620, 90))
        self.ooo.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.vacant = QLabel(self.frame_2)
        self.vacant.setObjectName(u"vacant")
        self.vacant.setGeometry(QRect(30, 180, 290, 90))
        self.vacant.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.dirty = QLabel(self.frame_2)
        self.dirty.setObjectName(u"dirty")
        self.dirty.setGeometry(QRect(360, 180, 290, 90))
        self.dirty.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.occ = QLabel(self.frame_2)
        self.occ.setObjectName(u"occ")
        self.occ.setGeometry(QRect(30, 290, 290, 90))
        self.occ.setStyleSheet(u"QFrame {\n"
"    background-color: white;\n"
"    border: 1px solid #D8C3A5;\n"
"    border-radius: 12px;\n"
"}")
        self.label_5 = QLabel(self.frame_2)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setGeometry(QRect(520, 100, 100, 40))
        self.label_5.setStyleSheet(u"color: #D63031;")
        self.label_5.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_6 = QLabel(self.frame_2)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(530, 205, 90, 40))
        self.label_6.setStyleSheet(u"color: #F39C12;")
        self.label_6.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_7 = QLabel(self.frame_2)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(530, 315, 90, 40))
        self.label_7.setStyleSheet(u"color: #6B3F1D;")
        self.label_7.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_8 = QLabel(self.frame_2)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(210, 205, 90, 40))
        self.label_8.setStyleSheet(u"color: #27AE60;")
        self.label_8.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_9 = QLabel(self.frame_2)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setGeometry(QRect(210, 315, 90, 40))
        self.label_9.setStyleSheet(u"color: #2980B9;")
        self.label_9.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.tabWidget.addTab(self.tab_main, "")
        self.tab_guest = QWidget()
        self.tab_guest.setObjectName(u"tab_guest")
        self.frame_guest_search = QFrame(self.tab_guest)
        self.frame_guest_search.setObjectName(u"frame_guest_search")
        self.frame_guest_search.setGeometry(QRect(20, 20, 1320, 70))
        self.frame_guest_search.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_guest_search.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_guest_search.setFrameShadow(QFrame.Shadow.Raised)
        self.lineEdit_guest_search = QLineEdit(self.frame_guest_search)
        self.lineEdit_guest_search.setObjectName(u"lineEdit_guest_search")
        self.lineEdit_guest_search.setGeometry(QRect(20, 15, 500, 40))
        self.lineEdit_guest_search.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 12pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #8B5A2B;\n"
"}")
        self.btn_guest_search = QPushButton(self.frame_guest_search)
        self.btn_guest_search.setObjectName(u"btn_guest_search")
        self.btn_guest_search.setGeometry(QRect(570, 15, 100, 40))
        self.btn_guest_search.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    color: #8B5A2B;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #E4D2BF;\n"
"}")
        self.btn_guest_refresh = QPushButton(self.frame_guest_search)
        self.btn_guest_refresh.setObjectName(u"btn_guest_refresh")
        self.btn_guest_refresh.setGeometry(QRect(730, 15, 100, 40))
        self.btn_guest_refresh.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    color: #8B5A2B;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #E4D2BF;\n"
"}")
        self.btn_guest_refresh_2 = QPushButton(self.frame_guest_search)
        self.btn_guest_refresh_2.setObjectName(u"btn_guest_refresh_2")
        self.btn_guest_refresh_2.setGeometry(QRect(890, 15, 100, 40))
        self.btn_guest_refresh_2.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    color: white;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #5A3218;\n"
"}")
        self.frame_guest_list = QFrame(self.tab_guest)
        self.frame_guest_list.setObjectName(u"frame_guest_list")
        self.frame_guest_list.setGeometry(QRect(20, 110, 1320, 380))
        self.frame_guest_list.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_guest_list.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_guest_list.setFrameShadow(QFrame.Shadow.Raised)
        self.tableWidget_guest = QTableWidget(self.frame_guest_list)
        self.tableWidget_guest.setObjectName(u"tableWidget_guest")
        self.tableWidget_guest.setGeometry(QRect(10, 10, 1300, 360))
        self.tableWidget_guest.setStyleSheet(u"QTableWidget {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"    gridline-color: #E5D3BF;\n"
"    selection-background-color: #D7B899;\n"
"    selection-color: black;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    padding: 5px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}")
        self.frame_guest_detail = QFrame(self.tab_guest)
        self.frame_guest_detail.setObjectName(u"frame_guest_detail")
        self.frame_guest_detail.setGeometry(QRect(20, 500, 1320, 280))
        self.frame_guest_detail.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_guest_detail.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_guest_detail.setFrameShadow(QFrame.Shadow.Raised)
        self.label_10 = QLabel(self.frame_guest_detail)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setGeometry(QRect(20, 15, 200, 30))
        font1 = QFont()
        font1.setPointSize(16)
        font1.setBold(True)
        self.label_10.setFont(font1)
        self.label_10.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.label_10.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_11 = QLabel(self.frame_guest_detail)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setGeometry(QRect(40, 70, 100, 30))
        self.label_11.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_11.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_12 = QLabel(self.frame_guest_detail)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setGeometry(QRect(40, 120, 100, 30))
        self.label_12.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_12.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_13 = QLabel(self.frame_guest_detail)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setGeometry(QRect(40, 170, 100, 30))
        self.label_13.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_13.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_14 = QLabel(self.frame_guest_detail)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setGeometry(QRect(500, 70, 100, 30))
        self.label_14.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_14.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_15 = QLabel(self.frame_guest_detail)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setGeometry(QRect(500, 120, 100, 30))
        self.label_15.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_15.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_16 = QLabel(self.frame_guest_detail)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setGeometry(QRect(500, 170, 100, 30))
        self.label_16.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_16.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.pushButton = QPushButton(self.frame_guest_detail)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setGeometry(QRect(1050, 90, 120, 45))
        self.pushButton.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #4A2A12;\n"
"}")
        self.pushButton_2 = QPushButton(self.frame_guest_detail)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setGeometry(QRect(1050, 150, 120, 45))
        self.pushButton_2.setStyleSheet(u"QPushButton {\n"
"    background-color: #2B2B2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #404040;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #1A1A1A;\n"
"}")
        self.lineEdit = QLineEdit(self.frame_guest_detail)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setGeometry(QRect(150, 70, 250, 35))
        self.lineEdit.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.lineEdit_2 = QLineEdit(self.frame_guest_detail)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setGeometry(QRect(150, 120, 250, 35))
        self.lineEdit_2.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lineEdit_3 = QLineEdit(self.frame_guest_detail)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        self.lineEdit_3.setGeometry(QRect(150, 170, 250, 35))
        self.lineEdit_3.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lineEdit_4 = QLineEdit(self.frame_guest_detail)
        self.lineEdit_4.setObjectName(u"lineEdit_4")
        self.lineEdit_4.setGeometry(QRect(610, 70, 250, 35))
        self.lineEdit_4.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lineEdit_5 = QLineEdit(self.frame_guest_detail)
        self.lineEdit_5.setObjectName(u"lineEdit_5")
        self.lineEdit_5.setGeometry(QRect(610, 120, 180, 35))
        self.lineEdit_5.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lineEdit_6 = QLineEdit(self.frame_guest_detail)
        self.lineEdit_6.setObjectName(u"lineEdit_6")
        self.lineEdit_6.setGeometry(QRect(610, 170, 120, 35))
        self.lineEdit_6.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.tabWidget.addTab(self.tab_guest, "")
        self.tab_reservation = QWidget()
        self.tab_reservation.setObjectName(u"tab_reservation")
        self.frame_guest_list_2 = QFrame(self.tab_reservation)
        self.frame_guest_list_2.setObjectName(u"frame_guest_list_2")
        self.frame_guest_list_2.setGeometry(QRect(20, 100, 1320, 380))
        self.frame_guest_list_2.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_guest_list_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_guest_list_2.setFrameShadow(QFrame.Shadow.Raised)
        self.tableWidget_guest_2 = QTableWidget(self.frame_guest_list_2)
        self.tableWidget_guest_2.setObjectName(u"tableWidget_guest_2")
        self.tableWidget_guest_2.setGeometry(QRect(10, 10, 1300, 360))
        self.tableWidget_guest_2.setStyleSheet(u"QTableWidget {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"    gridline-color: #E5D3BF;\n"
"    selection-background-color: #D7B899;\n"
"    selection-color: black;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    padding: 5px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}")
        self.frame_guest_detail_2 = QFrame(self.tab_reservation)
        self.frame_guest_detail_2.setObjectName(u"frame_guest_detail_2")
        self.frame_guest_detail_2.setGeometry(QRect(20, 500, 1320, 280))
        self.frame_guest_detail_2.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_guest_detail_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_guest_detail_2.setFrameShadow(QFrame.Shadow.Raised)
        self.label_17 = QLabel(self.frame_guest_detail_2)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setGeometry(QRect(20, 15, 200, 30))
        self.label_17.setFont(font1)
        self.label_17.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.label_17.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_18 = QLabel(self.frame_guest_detail_2)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setGeometry(QRect(40, 70, 100, 30))
        self.label_18.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_18.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_19 = QLabel(self.frame_guest_detail_2)
        self.label_19.setObjectName(u"label_19")
        self.label_19.setGeometry(QRect(40, 170, 100, 30))
        self.label_19.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_19.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_20 = QLabel(self.frame_guest_detail_2)
        self.label_20.setObjectName(u"label_20")
        self.label_20.setGeometry(QRect(40, 220, 100, 30))
        self.label_20.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_20.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_21 = QLabel(self.frame_guest_detail_2)
        self.label_21.setObjectName(u"label_21")
        self.label_21.setGeometry(QRect(430, 70, 100, 30))
        self.label_21.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_21.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_22 = QLabel(self.frame_guest_detail_2)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setGeometry(QRect(430, 120, 100, 30))
        self.label_22.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_22.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_23 = QLabel(self.frame_guest_detail_2)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setGeometry(QRect(430, 170, 100, 30))
        self.label_23.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_23.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.pushButton_3 = QPushButton(self.frame_guest_detail_2)
        self.pushButton_3.setObjectName(u"pushButton_3")
        self.pushButton_3.setGeometry(QRect(1180, 70, 100, 45))
        self.pushButton_3.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #4A2A12;\n"
"}")
        self.pushButton_4 = QPushButton(self.frame_guest_detail_2)
        self.pushButton_4.setObjectName(u"pushButton_4")
        self.pushButton_4.setGeometry(QRect(1180, 125, 100, 45))
        self.pushButton_4.setStyleSheet(u"QPushButton {\n"
"    background-color: #2C3E50;\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"   background-color: #34495E;\n"
"}")
        self.lineEdit_7 = QLineEdit(self.frame_guest_detail_2)
        self.lineEdit_7.setObjectName(u"lineEdit_7")
        self.lineEdit_7.setGeometry(QRect(150, 70, 250, 35))
        self.lineEdit_7.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.lineEdit_8 = QLineEdit(self.frame_guest_detail_2)
        self.lineEdit_8.setObjectName(u"lineEdit_8")
        self.lineEdit_8.setGeometry(QRect(150, 170, 250, 35))
        self.lineEdit_8.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lineEdit_9 = QLineEdit(self.frame_guest_detail_2)
        self.lineEdit_9.setObjectName(u"lineEdit_9")
        self.lineEdit_9.setGeometry(QRect(150, 220, 250, 35))
        self.lineEdit_9.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.pushButton_5 = QPushButton(self.frame_guest_detail_2)
        self.pushButton_5.setObjectName(u"pushButton_5")
        self.pushButton_5.setGeometry(QRect(1180, 180, 100, 45))
        self.pushButton_5.setStyleSheet(u"QPushButton {\n"
"    background-color: #7B241C;\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"background-color: #922B21;")
        self.label_24 = QLabel(self.frame_guest_detail_2)
        self.label_24.setObjectName(u"label_24")
        self.label_24.setGeometry(QRect(40, 120, 100, 30))
        self.label_24.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_24.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_13 = QLineEdit(self.frame_guest_detail_2)
        self.lineEdit_13.setObjectName(u"lineEdit_13")
        self.lineEdit_13.setGeometry(QRect(150, 120, 250, 35))
        self.lineEdit_13.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.comboBox = QComboBox(self.frame_guest_detail_2)
        self.comboBox.setObjectName(u"comboBox")
        self.comboBox.setGeometry(QRect(540, 70, 180, 35))
        self.label_25 = QLabel(self.frame_guest_detail_2)
        self.label_25.setObjectName(u"label_25")
        self.label_25.setGeometry(QRect(430, 220, 100, 30))
        self.label_25.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_25.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_14 = QLineEdit(self.frame_guest_detail_2)
        self.lineEdit_14.setObjectName(u"lineEdit_14")
        self.lineEdit_14.setGeometry(QRect(540, 220, 120, 35))
        self.lineEdit_14.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.label_26 = QLabel(self.frame_guest_detail_2)
        self.label_26.setObjectName(u"label_26")
        self.label_26.setGeometry(QRect(780, 70, 100, 30))
        self.label_26.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_26.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_15 = QLineEdit(self.frame_guest_detail_2)
        self.lineEdit_15.setObjectName(u"lineEdit_15")
        self.lineEdit_15.setGeometry(QRect(890, 70, 250, 35))
        self.lineEdit_15.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.label_27 = QLabel(self.frame_guest_detail_2)
        self.label_27.setObjectName(u"label_27")
        self.label_27.setGeometry(QRect(780, 120, 100, 30))
        self.label_27.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_27.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_16 = QLineEdit(self.frame_guest_detail_2)
        self.lineEdit_16.setObjectName(u"lineEdit_16")
        self.lineEdit_16.setGeometry(QRect(890, 120, 180, 35))
        self.lineEdit_16.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.label_28 = QLabel(self.frame_guest_detail_2)
        self.label_28.setObjectName(u"label_28")
        self.label_28.setGeometry(QRect(780, 170, 100, 30))
        self.label_28.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_28.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.textEdit = QTextEdit(self.frame_guest_detail_2)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setGeometry(QRect(890, 170, 250, 85))
        self.textEdit.setAutoFillBackground(False)
        self.textEdit.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.dateEdit = QDateEdit(self.frame_guest_detail_2)
        self.dateEdit.setObjectName(u"dateEdit")
        self.dateEdit.setGeometry(QRect(540, 120, 180, 35))
        self.dateEdit.setStyleSheet(u"QDateEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 8px;\n"
"}")
        self.dateEdit_2 = QDateEdit(self.frame_guest_detail_2)
        self.dateEdit_2.setObjectName(u"dateEdit_2")
        self.dateEdit_2.setGeometry(QRect(540, 170, 180, 35))
        self.dateEdit_2.setStyleSheet(u"QDateEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 8px;\n"
"}")
        self.frame_guest_search_2 = QFrame(self.tab_reservation)
        self.frame_guest_search_2.setObjectName(u"frame_guest_search_2")
        self.frame_guest_search_2.setGeometry(QRect(20, 20, 1320, 70))
        self.frame_guest_search_2.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_guest_search_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_guest_search_2.setFrameShadow(QFrame.Shadow.Raised)
        self.lineEdit_guest_search_2 = QLineEdit(self.frame_guest_search_2)
        self.lineEdit_guest_search_2.setObjectName(u"lineEdit_guest_search_2")
        self.lineEdit_guest_search_2.setGeometry(QRect(20, 15, 500, 40))
        self.lineEdit_guest_search_2.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 12pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #8B5A2B;\n"
"}")
        self.btn_guest_search_2 = QPushButton(self.frame_guest_search_2)
        self.btn_guest_search_2.setObjectName(u"btn_guest_search_2")
        self.btn_guest_search_2.setGeometry(QRect(570, 15, 100, 40))
        self.btn_guest_search_2.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    color: #8B5A2B;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #E4D2BF;\n"
"}")
        self.btn_guest_refresh_3 = QPushButton(self.frame_guest_search_2)
        self.btn_guest_refresh_3.setObjectName(u"btn_guest_refresh_3")
        self.btn_guest_refresh_3.setGeometry(QRect(730, 15, 100, 40))
        self.btn_guest_refresh_3.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    color: #8B5A2B;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #E4D2BF;\n"
"}")
        self.btn_guest_refresh_4 = QPushButton(self.frame_guest_search_2)
        self.btn_guest_refresh_4.setObjectName(u"btn_guest_refresh_4")
        self.btn_guest_refresh_4.setGeometry(QRect(890, 15, 100, 40))
        self.btn_guest_refresh_4.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    color: white;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #5A3218;\n"
"}")
        self.tabWidget.addTab(self.tab_reservation, "")
        self.tab_room = QWidget()
        self.tab_room.setObjectName(u"tab_room")
        self.frame_3 = QFrame(self.tab_room)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setGeometry(QRect(20, 20, 1320, 70))
        self.frame_3.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.lineEdit_21 = QLineEdit(self.frame_3)
        self.lineEdit_21.setObjectName(u"lineEdit_21")
        self.lineEdit_21.setGeometry(QRect(20, 15, 600, 40))
        self.lineEdit_21.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 12pt;\n"
"    color: #3B2415;\n"
"}\n"
"\n"
"QLineEdit:focus {\n"
"    border: 2px solid #8B5A2B;\n"
"}")
        self.btn_guest_refresh_7 = QPushButton(self.frame_3)
        self.btn_guest_refresh_7.setObjectName(u"btn_guest_refresh_7")
        self.btn_guest_refresh_7.setGeometry(QRect(930, 15, 120, 40))
        self.btn_guest_refresh_7.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    color: #8B5A2B;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}")
        self.btn_guest_refresh_8 = QPushButton(self.frame_3)
        self.btn_guest_refresh_8.setObjectName(u"btn_guest_refresh_8")
        self.btn_guest_refresh_8.setGeometry(QRect(1070, 15, 120, 40))
        self.btn_guest_refresh_8.setStyleSheet(u"QPushButton {\n"
"    background-color: #2C3E50;\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"background-color: #34495E;")
        self.btn_guest_refresh_10 = QPushButton(self.frame_3)
        self.btn_guest_refresh_10.setObjectName(u"btn_guest_refresh_10")
        self.btn_guest_refresh_10.setGeometry(QRect(810, 15, 100, 40))
        self.btn_guest_refresh_10.setStyleSheet(u"QPushButton {\n"
"    background-color: #FFFFFF;\n"
"    color: #8B5A2B;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #F3E6D8;\n"
"}")
        self.frame_4 = QFrame(self.tab_room)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setGeometry(QRect(20, 100, 1320, 330))
        self.frame_4.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.tableWidget = QTableWidget(self.frame_4)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setGeometry(QRect(10, 10, 1300, 310))
        self.tableWidget.setStyleSheet(u"QTableWidget {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    gridline-color: #E5D3BF;\n"
"    selection-background-color: #D7B899;\n"
"    selection-color: black;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    padding: 6px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}")
        self.frame_5 = QFrame(self.tab_room)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setGeometry(QRect(20, 450, 1320, 280))
        self.frame_5.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.label_37 = QLabel(self.frame_5)
        self.label_37.setObjectName(u"label_37")
        self.label_37.setGeometry(QRect(40, 170, 100, 30))
        self.label_37.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_37.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_38 = QLabel(self.frame_5)
        self.label_38.setObjectName(u"label_38")
        self.label_38.setGeometry(QRect(40, 220, 100, 30))
        self.label_38.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_38.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_22 = QLineEdit(self.frame_5)
        self.lineEdit_22.setObjectName(u"lineEdit_22")
        self.lineEdit_22.setGeometry(QRect(150, 70, 220, 35))
        self.lineEdit_22.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.label_39 = QLabel(self.frame_5)
        self.label_39.setObjectName(u"label_39")
        self.label_39.setGeometry(QRect(40, 120, 100, 30))
        self.label_39.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_39.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_23 = QLineEdit(self.frame_5)
        self.lineEdit_23.setObjectName(u"lineEdit_23")
        self.lineEdit_23.setGeometry(QRect(150, 170, 100, 35))
        self.lineEdit_23.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lineEdit_24 = QLineEdit(self.frame_5)
        self.lineEdit_24.setObjectName(u"lineEdit_24")
        self.lineEdit_24.setGeometry(QRect(150, 220, 100, 35))
        self.lineEdit_24.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lineEdit_25 = QLineEdit(self.frame_5)
        self.lineEdit_25.setObjectName(u"lineEdit_25")
        self.lineEdit_25.setGeometry(QRect(150, 120, 180, 35))
        self.lineEdit_25.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.label_40 = QLabel(self.frame_5)
        self.label_40.setObjectName(u"label_40")
        self.label_40.setGeometry(QRect(20, 15, 200, 30))
        self.label_40.setFont(font1)
        self.label_40.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.label_40.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_41 = QLabel(self.frame_5)
        self.label_41.setObjectName(u"label_41")
        self.label_41.setGeometry(QRect(40, 70, 100, 30))
        self.label_41.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_41.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.btn_guest_refresh_11 = QPushButton(self.frame_5)
        self.btn_guest_refresh_11.setObjectName(u"btn_guest_refresh_11")
        self.btn_guest_refresh_11.setGeometry(QRect(1000, 220, 120, 40))
        self.btn_guest_refresh_11.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}")
        self.btn_guest_refresh_9 = QPushButton(self.frame_5)
        self.btn_guest_refresh_9.setObjectName(u"btn_guest_refresh_9")
        self.btn_guest_refresh_9.setGeometry(QRect(1150, 220, 120, 40))
        self.btn_guest_refresh_9.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #6B3F1D;\n"
"}")
        self.tabWidget.addTab(self.tab_room, "")
        self.tab_upgrade = QWidget()
        self.tab_upgrade.setObjectName(u"tab_upgrade")
        self.frame_guest_search_3 = QFrame(self.tab_upgrade)
        self.frame_guest_search_3.setObjectName(u"frame_guest_search_3")
        self.frame_guest_search_3.setGeometry(QRect(20, 20, 1320, 70))
        self.frame_guest_search_3.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_guest_search_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_guest_search_3.setFrameShadow(QFrame.Shadow.Raised)
        self.btn_guest_refresh_12 = QPushButton(self.frame_guest_search_3)
        self.btn_guest_refresh_12.setObjectName(u"btn_guest_refresh_12")
        self.btn_guest_refresh_12.setGeometry(QRect(340, 15, 140, 40))
        self.btn_guest_refresh_12.setStyleSheet(u"QPushButton {\n"
"    background-color: white;\n"
"    color: #8B5A2B;\n"
"    border: 1px solid #8B5A2B;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}")
        self.btn_guest_refresh_13 = QPushButton(self.frame_guest_search_3)
        self.btn_guest_refresh_13.setObjectName(u"btn_guest_refresh_13")
        self.btn_guest_refresh_13.setGeometry(QRect(500, 15, 120, 40))
        self.btn_guest_refresh_13.setStyleSheet(u"QPushButton {\n"
"    background-color: #D4A017;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #B8860B;\n"
"}")
        self.comboBox_2 = QComboBox(self.frame_guest_search_3)
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.setObjectName(u"comboBox_2")
        self.comboBox_2.setGeometry(QRect(20, 15, 300, 40))
        self.frame_6 = QFrame(self.tab_upgrade)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setGeometry(QRect(20, 100, 1320, 380))
        self.frame_6.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_6.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Shadow.Raised)
        self.tableWidget_2 = QTableWidget(self.frame_6)
        self.tableWidget_2.setObjectName(u"tableWidget_2")
        self.tableWidget_2.setGeometry(QRect(10, 10, 1300, 360))
        self.tableWidget_2.setStyleSheet(u"QTableWidget {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    gridline-color: #E5D3BF;\n"
"    selection-background-color: #D7B899;\n"
"    selection-color: black;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    padding: 6px;\n"
"    border: none;\n"
"    font-weight: bold;\n"
"}")
        self.frame_7 = QFrame(self.tab_upgrade)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setGeometry(QRect(20, 500, 1320, 250))
        self.frame_7.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 10px;\n"
"}")
        self.frame_7.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Shadow.Raised)
        self.label_42 = QLabel(self.frame_7)
        self.label_42.setObjectName(u"label_42")
        self.label_42.setGeometry(QRect(20, 15, 200, 30))
        self.label_42.setFont(font1)
        self.label_42.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 12px;\n"
"}")
        self.label_42.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_43 = QLabel(self.frame_7)
        self.label_43.setObjectName(u"label_43")
        self.label_43.setGeometry(QRect(430, 70, 100, 30))
        self.label_43.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_43.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_44 = QLabel(self.frame_7)
        self.label_44.setObjectName(u"label_44")
        self.label_44.setGeometry(QRect(40, 120, 100, 30))
        self.label_44.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_44.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_26 = QLineEdit(self.frame_7)
        self.lineEdit_26.setObjectName(u"lineEdit_26")
        self.lineEdit_26.setGeometry(QRect(540, 70, 220, 35))
        self.lineEdit_26.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lineEdit_27 = QLineEdit(self.frame_7)
        self.lineEdit_27.setObjectName(u"lineEdit_27")
        self.lineEdit_27.setGeometry(QRect(540, 120, 100, 35))
        self.lineEdit_27.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.label_45 = QLabel(self.frame_7)
        self.label_45.setObjectName(u"label_45")
        self.label_45.setGeometry(QRect(40, 70, 100, 30))
        self.label_45.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_45.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.label_46 = QLabel(self.frame_7)
        self.label_46.setObjectName(u"label_46")
        self.label_46.setGeometry(QRect(430, 120, 100, 30))
        self.label_46.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_46.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_28 = QLineEdit(self.frame_7)
        self.lineEdit_28.setObjectName(u"lineEdit_28")
        self.lineEdit_28.setGeometry(QRect(150, 120, 180, 35))
        self.lineEdit_28.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.lineEdit_29 = QLineEdit(self.frame_7)
        self.lineEdit_29.setObjectName(u"lineEdit_29")
        self.lineEdit_29.setGeometry(QRect(150, 70, 220, 35))
        self.lineEdit_29.setStyleSheet(u"QLineEdit {\n"
"    background-color: #F5F5F5;\n"
"    border: 1px solid #D8D8D8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"}")
        self.label_47 = QLabel(self.frame_7)
        self.label_47.setObjectName(u"label_47")
        self.label_47.setGeometry(QRect(780, 70, 890, 30))
        self.label_47.setStyleSheet(u"QLabel {\n"
"    border: none;\n"
"    color: #5A3218;\n"
"    font-size: 11pt;\n"
"    font-weight: bold;\n"
"}")
        self.label_47.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_30 = QLineEdit(self.frame_7)
        self.lineEdit_30.setObjectName(u"lineEdit_30")
        self.lineEdit_30.setGeometry(QRect(890, 70, 300, 100))
        self.lineEdit_30.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.tabWidget.addTab(self.tab_upgrade, "")
        self.tab_profile = QWidget()
        self.tab_profile.setObjectName(u"tab_profile")
        self.frame = QFrame(self.tab_profile)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(380, 30, 600, 600))
        self.frame.setStyleSheet(u"QFrame {\n"
"    background-color: #FFFDF8;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 16px;\n"
"}")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.label_29 = QLabel(self.frame)
        self.label_29.setObjectName(u"label_29")
        self.label_29.setGeometry(QRect(180, 30, 240, 40))
        self.label_29.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 18pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_29.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_30 = QLabel(self.frame)
        self.label_30.setObjectName(u"label_30")
        self.label_30.setGeometry(QRect(70, 110, 100, 30))
        self.label_30.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_30.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_10 = QLineEdit(self.frame)
        self.lineEdit_10.setObjectName(u"lineEdit_10")
        self.lineEdit_10.setGeometry(QRect(210, 110, 300, 30))
        self.lineEdit_10.setStyleSheet(u"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    border: 1px solid #D6C6B8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    color: #666666;\n"
"    font-size: 11pt;\n"
"}")
        self.label_31 = QLabel(self.frame)
        self.label_31.setObjectName(u"label_31")
        self.label_31.setGeometry(QRect(70, 160, 100, 30))
        self.label_31.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_31.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_11 = QLineEdit(self.frame)
        self.lineEdit_11.setObjectName(u"lineEdit_11")
        self.lineEdit_11.setGeometry(QRect(210, 160, 300, 30))
        self.lineEdit_11.setStyleSheet(u"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    border: 1px solid #D6C6B8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    color: #666666;\n"
"    font-size: 11pt;\n"
"}")
        self.label_32 = QLabel(self.frame)
        self.label_32.setObjectName(u"label_32")
        self.label_32.setGeometry(QRect(70, 210, 100, 30))
        self.label_32.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_32.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_12 = QLineEdit(self.frame)
        self.lineEdit_12.setObjectName(u"lineEdit_12")
        self.lineEdit_12.setGeometry(QRect(210, 210, 300, 35))
        self.lineEdit_12.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    color: #3B2415;\n"
"}")
        self.label_33 = QLabel(self.frame)
        self.label_33.setObjectName(u"label_33")
        self.label_33.setGeometry(QRect(70, 260, 100, 30))
        self.label_33.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_33.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_17 = QLineEdit(self.frame)
        self.lineEdit_17.setObjectName(u"lineEdit_17")
        self.lineEdit_17.setGeometry(QRect(210, 260, 300, 35))
        self.lineEdit_17.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.label_34 = QLabel(self.frame)
        self.label_34.setObjectName(u"label_34")
        self.label_34.setGeometry(QRect(70, 310, 100, 30))
        self.label_34.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_34.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.lineEdit_18 = QLineEdit(self.frame)
        self.lineEdit_18.setObjectName(u"lineEdit_18")
        self.lineEdit_18.setGeometry(QRect(210, 310, 300, 35))
        self.lineEdit_18.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lineEdit_19 = QLineEdit(self.frame)
        self.lineEdit_19.setObjectName(u"lineEdit_19")
        self.lineEdit_19.setGeometry(QRect(210, 360, 300, 35))
        self.lineEdit_19.setStyleSheet(u"QLineEdit {\n"
"    background-color: white;\n"
"    border: 1px solid #C8A57E;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    font-size: 11pt;\n"
"}")
        self.lineEdit_20 = QLineEdit(self.frame)
        self.lineEdit_20.setObjectName(u"lineEdit_20")
        self.lineEdit_20.setGeometry(QRect(210, 410, 300, 35))
        self.lineEdit_20.setStyleSheet(u"QLineEdit[readOnly=\"true\"] {\n"
"    background-color: #F5F3EF;\n"
"    border: 1px solid #D6C6B8;\n"
"    border-radius: 8px;\n"
"    padding-left: 10px;\n"
"    color: #666666;\n"
"    font-size: 11pt;\n"
"}")
        self.label_35 = QLabel(self.frame)
        self.label_35.setObjectName(u"label_35")
        self.label_35.setGeometry(QRect(70, 360, 100, 30))
        self.label_35.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_35.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.label_36 = QLabel(self.frame)
        self.label_36.setObjectName(u"label_36")
        self.label_36.setGeometry(QRect(70, 410, 100, 30))
        self.label_36.setStyleSheet(u"QLabel {\n"
"    color: #6B3F1D;\n"
"    font-size: 15pt;\n"
"    font-weight: bold;\n"
"    border: none;\n"
"}")
        self.label_36.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.btn_guest_refresh_5 = QPushButton(self.frame)
        self.btn_guest_refresh_5.setObjectName(u"btn_guest_refresh_5")
        self.btn_guest_refresh_5.setGeometry(QRect(210, 500, 140, 45))
        self.btn_guest_refresh_5.setStyleSheet(u"QPushButton {\n"
"    background-color: #8B5A2B;\n"
"    color: white;\n"
"    border: none;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}")
        self.btn_guest_refresh_6 = QPushButton(self.frame)
        self.btn_guest_refresh_6.setObjectName(u"btn_guest_refresh_6")
        self.btn_guest_refresh_6.setGeometry(QRect(370, 500, 140, 45))
        self.btn_guest_refresh_6.setStyleSheet(u"QPushButton {\n"
"    background-color: #2C3E50;\n"
"    color: white;\n"
"    border-radius: 8px;\n"
"    font-weight: bold;\n"
"}\n"
"background-color: #34495E;")
        self.tabWidget.addTab(self.tab_profile, "")
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.today_2.setText(QCoreApplication.translate("MainWindow", u"\uc624\ub298 \ud604\ud669 ", None))
        self.av.setText(QCoreApplication.translate("MainWindow", u"\uc0ac\uc6a9 \uac00\ub2a5 \uac1d\uc2e4", None))
        self.checki.setText(QCoreApplication.translate("MainWindow", u"\uccb4\ud06c\uc778 \uc608\uc815", None))
        self.checko.setText(QCoreApplication.translate("MainWindow", u"\uccb4\ud06c\uc544\uc6c3 \uc608\uc815", None))
        self.upgr.setText(QCoreApplication.translate("MainWindow", u"\uc5c5\uadf8\ub808\uc774\ub4dc \ub300\uc0c1", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.situation.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ud604\ud669", None))
        self.rooms.setText(QCoreApplication.translate("MainWindow", u"\U0001f514 Total Rooms", None))
        self.ooo.setText(QCoreApplication.translate("MainWindow", u"\U0001f6ab Out Of Order", None))
        self.vacant.setText(QCoreApplication.translate("MainWindow", u"\U0001f7e2 Vacant Clean", None))
        self.dirty.setText(QCoreApplication.translate("MainWindow", u"\U0001f7e1 Vacant Dirty", None))
        self.occ.setText(QCoreApplication.translate("MainWindow", u"\U0001f535 Occupied Clean", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"TextLabel", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_main), QCoreApplication.translate("MainWindow", u"\U0001f4ca \U0000ba54\U0000c778\U0000d654\U0000ba74", None))
        self.lineEdit_guest_search.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\ubc88\ud638, \uace0\uac1d\uba85, \uc5f0\ub77d\ucc98 \uac80\uc0c9 ", None))
        self.btn_guest_search.setText(QCoreApplication.translate("MainWindow", u"\uc870\ud68c", None))
        self.btn_guest_refresh.setText(QCoreApplication.translate("MainWindow", u"\uc0c8\ub85c\uace0\uce68", None))
        self.btn_guest_refresh_2.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d \ub4f1\ub85d", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d \uc0c1\uc138 \uc815\ubcf4", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\ubc88\ud638", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\uba85", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\ub77d\ucc98", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"\ub9c8\uc9c0\ub9c9 \ubc29\ubb38\uc77c", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"\ubc29\ubb38 \ud69f\uc218", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"\uc218\uc815", None))
        self.pushButton_2.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d \uc815\ubcf4 \uc0ad\uc81c", None))
        self.lineEdit.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d \ubc88\ud638", None))
        self.lineEdit_2.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\uba85", None))
        self.lineEdit_3.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\ub77d\ucc98", None))
        self.lineEdit_4.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.lineEdit_5.setText(QCoreApplication.translate("MainWindow", u"\ub9c8\uc9c0\ub9c9 \ubc29\ubb38\uc77c", None))
        self.lineEdit_6.setText(QCoreApplication.translate("MainWindow", u"\ubc29\ubb38 \ud69f\uc218", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_guest), QCoreApplication.translate("MainWindow", u"\U0001f464 \U0000ace0\U0000ac1d\U0000ad00\U0000b9ac", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d \uc0c1\uc138 \uc815\ubcf4", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d\ubc88\ud638", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\uba85", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\ub77d\ucc98", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\ud0c0\uc785", None))
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"\uccb4\ud06c\uc778", None))
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"\uccb4\ud06c\uc544\uc6c3", None))
        self.pushButton_3.setText(QCoreApplication.translate("MainWindow", u"\uc218\uc815", None))
        self.pushButton_4.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d \ucde8\uc18c", None))
        self.lineEdit_7.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d\ubc88\ud638", None))
        self.lineEdit_8.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\uba85", None))
        self.lineEdit_9.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\ub77d\ucc98", None))
        self.pushButton_5.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d \uc0ad\uc81c", None))
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\ubc88\ud638", None))
        self.lineEdit_13.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d\ubc88\ud638", None))
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"\uc219\ubc15\uc77c\uc218", None))
        self.lineEdit_14.setText(QCoreApplication.translate("MainWindow", u"\ub0a0\uc9dc", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.lineEdit_15.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.label_27.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d\uae08\uc561", None))
        self.lineEdit_16.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.label_28.setText(QCoreApplication.translate("MainWindow", u"\uba54\ubaa8(\ube44\uace0)", None))
        self.lineEdit_guest_search_2.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d\ubc88\ud638, \uace0\uac1d\uba85 \uac80\uc0c9", None))
        self.btn_guest_search_2.setText(QCoreApplication.translate("MainWindow", u"\uc870\ud68c", None))
        self.btn_guest_refresh_3.setText(QCoreApplication.translate("MainWindow", u"\uc0c8\ub85c\uace0\uce68", None))
        self.btn_guest_refresh_4.setText(QCoreApplication.translate("MainWindow", u"\uc608\uc57d \uc0dd\uc131", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_reservation), QCoreApplication.translate("MainWindow", u"\U0001f4c5 \U0000c608\U0000c57d\U0000ad00\U0000b9ac", None))
        self.lineEdit_21.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\ubc88\ud638 \ub610\ub294 \uac1d\uc2e4\ud0c0\uc785 , \uce35\uc218 \uac80\uc0c9", None))
        self.btn_guest_refresh_7.setText(QCoreApplication.translate("MainWindow", u"\uc0c8\ub85c\uace0\uce68", None))
        self.btn_guest_refresh_8.setText(QCoreApplication.translate("MainWindow", u"\uc0c1\ud0dc\ubcc0\uacbd", None))
        self.btn_guest_refresh_10.setText(QCoreApplication.translate("MainWindow", u"\uac80\uc0c9", None))
        self.label_37.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\uce35", None))
        self.label_38.setText(QCoreApplication.translate("MainWindow", u"\ud3c9\uade0 \uac1d\ub2e8\uac00", None))
        self.lineEdit_22.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ubc88\ud638", None))
        self.label_39.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ud0c0\uc785", None))
        self.lineEdit_23.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\uce35", None))
        self.lineEdit_24.setText(QCoreApplication.translate("MainWindow", u"\ud3c9\uade0 \uac1d\ub2e8\uac00", None))
        self.lineEdit_25.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ud0c0\uc785", None))
        self.label_40.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \uc0c1\uc138 \uc815\ubcf4", None))
        self.label_41.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ubc88\ud638", None))
        self.btn_guest_refresh_11.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \uc815\ubcf4 \uc218\uc815", None))
        self.btn_guest_refresh_9.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \uc815\ubcf4 \ub4f1\ub85d", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_room), QCoreApplication.translate("MainWindow", u"\U0001f6cf\U0000fe0f \U0000ac1d\U0000c2e4\U0000ad00\U0000b9ac", None))
        self.btn_guest_refresh_12.setText(QCoreApplication.translate("MainWindow", u"\uc0c8\ub85c\uace0\uce68", None))
        self.btn_guest_refresh_13.setText(QCoreApplication.translate("MainWindow", u"\ucd94\ucc9c \uacc4\uc0b0", None))
        self.comboBox_2.setItemText(0, QCoreApplication.translate("MainWindow", u"Total", None))
        self.comboBox_2.setItemText(1, QCoreApplication.translate("MainWindow", u"High rate", None))
        self.comboBox_2.setItemText(2, QCoreApplication.translate("MainWindow", u"early booking", None))
        self.comboBox_2.setItemText(3, QCoreApplication.translate("MainWindow", u"visit count", None))
        self.comboBox_2.setItemText(4, QCoreApplication.translate("MainWindow", u"long term", None))

        self.label_42.setText(QCoreApplication.translate("MainWindow", u"\ucd94\ucc9c \uc0c1\uc138 \uc815\ubcf4", None))
        self.label_43.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\uce35", None))
        self.label_44.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ud0c0\uc785", None))
        self.lineEdit_26.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4\uce35", None))
        self.lineEdit_27.setText(QCoreApplication.translate("MainWindow", u"\ud3c9\uade0 \uac1d\ub2e8\uac00", None))
        self.label_45.setText(QCoreApplication.translate("MainWindow", u"\uace0\uac1d\uba85", None))
        self.label_46.setText(QCoreApplication.translate("MainWindow", u"\ud3c9\uade0 \uac1d\ub2e8\uac00", None))
        self.lineEdit_28.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ud0c0\uc785", None))
        self.lineEdit_29.setText(QCoreApplication.translate("MainWindow", u"\uac1d\uc2e4 \ubc88\ud638", None))
        self.label_47.setText(QCoreApplication.translate("MainWindow", u"\ucd94\ucc9c \uc0ac\uc720", None))
        self.lineEdit_30.setText("")
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_upgrade), QCoreApplication.translate("MainWindow", u"\u2b50 \uc5c5\uadf8\ub808\uc774\ub4dc \ucd94\ucc9c", None))
        self.label_29.setText(QCoreApplication.translate("MainWindow", u"\uacc4\uc815 \uc815\ubcf4 \uc124\uc815", None))
        self.label_30.setText(QCoreApplication.translate("MainWindow", u"\uc0ac\uc6d0\ubc88\ud638", None))
        self.lineEdit_10.setText("")
        self.label_31.setText(QCoreApplication.translate("MainWindow", u"\uc544\uc774\ub514", None))
        self.label_32.setText(QCoreApplication.translate("MainWindow", u"\uc774\ub984", None))
        self.label_33.setText(QCoreApplication.translate("MainWindow", u"\uc5f0\ub77d\ucc98", None))
        self.label_34.setText(QCoreApplication.translate("MainWindow", u"\uc774\uba54\uc77c", None))
        self.label_35.setText(QCoreApplication.translate("MainWindow", u"\ube44\ubc00\ubc88\ud638", None))
        self.label_36.setText(QCoreApplication.translate("MainWindow", u"\uad8c\ud55c", None))
        self.btn_guest_refresh_5.setText(QCoreApplication.translate("MainWindow", u"\uc218\uc815", None))
        self.btn_guest_refresh_6.setText(QCoreApplication.translate("MainWindow", u"\uc0ad\uc81c", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_profile), QCoreApplication.translate("MainWindow", u"\u2699\ufe0f \uacc4\uc815\uc815\ubcf4", None))
    # retranslateUi

