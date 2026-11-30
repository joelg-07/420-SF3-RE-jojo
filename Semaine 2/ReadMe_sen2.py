from pydoc import text

from PySide6.QtWidgets import QMainWindow, QApplication, QToolBar, QLabel, QStatusBar, QPushButton, QMenuBar, QMenu, \
    QWidget, QVBoxLayout, QDialog
from PySide6.QtGui import QAction


class App (QMainWindow):
    def __init__(self):
        super().__init__()

        fenetre = QMainWindow()
        self.setWindowTitle("Mon application")
        self.setCentralWidget(fenetre)

        self.barre_menu = QMenuBar()
        self.setMenuBar(self.barre_menu)

        self.barre_outils = QStatusBar()
        self.setStatusBar(self.barre_outils)

        self.menu_1 = QMenu(title= "&Menu1")
        self.menu_1.setStatusTip("conseil-1")

        self.action_1 = QAction(text="Action1",parent=self)
        self.action_1.triggered.connect(self.action_12)
        self.menu_1.addAction(self.action_1)

        self.menu_2 = QMenu(title="M&enu2")
        self.menu_2.setStatusTip("conseil-2")

        self.action_2 = QAction(text="Action2", parent=self)
        self.action_2.triggered.connect(self.action_22)
        self.menu_2.addAction(self.action_2)

        self.barre_menu.addMenu(self.menu_1)
        self.barre_menu.addMenu(self.menu_2)

        self.boutton = QPushButton("Boutons-1")
        self.boutton.pressed.connect(self.reacton_bouton)
        self.barre_outils.addWidget(self.boutton)

        self.chose = QWidget()
        self.disposition_chose = QVBoxLayout()
        self.chose.setLayout(self.disposition_chose)
        self.barre_outils.addWidget(self.chose)


        self.boutton_chiant = QPushButton("boutton chiant")
        self.boutton_chiant.pressed.connect(self.react_Dialog)
        self.disposition_chose.addWidget(self.boutton_chiant)


    def react_Dialog(self):
        self.texte = QDialog()
        self.dispo_dialg = QVBoxLayout()
        self.texte.setLayout(self.dispo_dialg)

        self.bouton_fermer = QPushButton("boutton fermer")
        self.bouton_fermer.pressed.connect(self.fermer_dialog)
        self.dispo_dialg.addWidget(self.bouton_fermer)


    def reacton_bouton(self):
        print("le bouton a été appuyé")

    def fermer_dialog(self):
        self.close()

    def action_12(self):
        pass

    def action_22(self):
        pass


# Création de l'application
app = QApplication()
# Creation de la fenêtre (la classe ci-haut)
App2 = App()
App2.show()
# execution
app.exec()

