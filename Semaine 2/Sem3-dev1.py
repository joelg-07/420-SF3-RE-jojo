from PySide6.QtWidgets import (QMainWindow, QApplication, QPushButton, QLabel,
                               QVBoxLayout, QWidget, QMenu, QMenuBar, QToolBar, QDialog, )
from PySide6.QtGui import QAction


class Sem3(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mon application")
        self.statusBar = self.statusBar()
        self.setStatusBar(self.statusBar)
        self.barre_menu = QMenuBar()
        self.barre_outils = QToolBar()
        self.setMenuBar(self.barre_menu)
        self.addToolBar(self.barre_outils)

        self.menu_1 = QMenu('&Menu1')
        self.menu_1.triggered.connect(self.jsp_menu_1)

        self.menu_2 = QMenu("M&enu2")

        self.barre_menu.addMenu(self.menu_1)
        self.barre_menu.addMenu(self.menu_2)

        self.actions_1 = QAction(text="Act-1", parent=self)
        self.actions_1.triggered.connect(self.action_1)
        self.menu_1.addAction(self.actions_1)

        self.actions_2 = QAction(text="Act-1", parent=self)
        self.actions_2.triggered.connect(self.action_2)
        self.menu_2.addAction(self.actions_2)

        self.bouton = QPushButton("boutton 2")
        self.bouton.pressed.connect(self.bouton_1)
        self.barre_outils.addWidget(self.bouton)

        self.page = QWidget()
        dispositon = QVBoxLayout()
        self.page.setLayout(dispositon)
        self.setCentralWidget(self.page)

        self.bouton_page = QPushButton("boutton-page")
        self.bouton_page.pressed.connect(self.bouton_2)
        dispositon.addWidget(self.bouton_page)

    def bouton_2(self):
        dialog = QDialog()

        disposition = QVBoxLayout()

        bouton = QPushButton("Fermer")
        bouton.clicked.connect(dialog.close)

        disposition.addWidget(bouton)

        dialog.setLayout(disposition)

        dialog.exec()

    def bouton_1(self):
        print("allo")

    def jsp_menu_1(self):
        self.statusBar.setStatusTip("Menu1")

    def action_1(self):
        pass

    def action_2(self):
        self.statusBar.setStatusTip("Menu2")


# Création de l'application
app = QApplication()
sem3 = Sem3()
sem3.show()
# execution
app.exec()
