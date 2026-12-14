from PySide6.QtWidgets import QMainWindow, QApplication, QToolBar, QLabel, QStatusBar, QPushButton, QMenuBar, QMenu, \
    QWidget, QVBoxLayout, QGridLayout, QDialog, QRadioButton, QButtonGroup, QLineEdit, QGroupBox
from PySide6.QtGui import QAction, QPixmap, QIcon, QMovie
#import Calculatrice des gaz parfait

class CalculatriceGaz(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Calculatrice des gaz parfaits")
        self.disposition = QGridLayout()
        self.fenetre = QWidget()

        self.bouton_pression = QRadioButton("Pression")
        self.bouton_volume = QRadioButton("Volume")
        self.bouton_mole = QRadioButton("Mole")
        self.bouton_temperature = QRadioButton("Température")

        self.groupe_options_2 = QGroupBox()
        self.groupe_options_2.setCheckable(True)
        disposition_options_2 = QVBoxLayout()
        disposition_options_2.addWidget(self.bouton_pression)
        disposition_options_2.addWidget(self.bouton_volume)
        disposition_options_2.addWidget(self.bouton_mole)
        disposition_options_2.addWidget(self.bouton_temperature)
        self.groupe_options_2.setLayout(disposition_options_2)

        self.groupe_boutons = QButtonGroup()
        self.disposition_gr_bouton = QVBoxLayout()
        self.groupe_boutons.addButton(self.bouton_pression, 0)
        self.groupe_boutons.addButton(self.bouton_temperature, 1)
        self.groupe_boutons.addButton(self.bouton_mole, 2)
        self.groupe_boutons.addButton(self.bouton_volume, 3)
        self.bouton_choisi = self.groupe_boutons.checkedId()
        self.groupe_boutons.idClicked.connect(self.bouton_selectionner(self.bouton_choisi))

        self.bouton_calculer = QPushButton("CALCUlER")
        self.bouton_calculer.clicked.connect(self.calculer_formule(self.bouton_choisi))

        self.texte_pression = QLineEdit()
        self.texte_volume = QLineEdit()
        self.texte_mole = QLineEdit()
        self.texte_temperature = QLineEdit()

        self.libelle_pression = QLabel(" kPa")
        self.libelle_volume = QLabel(" L")
        self.libelle_mole = QLabel(" mol")
        self.libelle_temperatue = QLabel("K,°C »,°F ")

        self.disposition.addWidget(self.groupe_options_2, 0, 0, 4, 1)

        self.disposition.addWidget(self.texte_pression, 0, 1)
        self.disposition.addWidget(self.texte_temperature, 1, 1)
        self.disposition.addWidget(self.texte_volume, 2, 1)
        self.disposition.addWidget(self.texte_mole, 3, 1)

        self.disposition.addWidget(self.libelle_pression, 0, 2)
        self.disposition.addWidget(self.libelle_temperatue, 1, 2)
        self.disposition.addWidget(self.libelle_volume, 2, 2)
        self.disposition.addWidget(self.libelle_mole, 3, 2)

        self.fenetre.setLayout(self.disposition)
        self.setCentralWidget(self.fenetre)

    def bouton_selectionner(self, id_bouton_choisi):
        if id_bouton_choisi == 0:
            self.texte_pression.setEnabled(False)
            self.texte_pression.clear()
            self.texte_temperature.setEnabled(True)
            self.texte_mole.setEnabled(True)
            self.texte_volume.setEnabled(True)
        elif id_bouton_choisi == 1:
            self.texte_pression.setEnabled(True)
            self.texte_temperature.setEnabled(False)
            self.texte_temperature.clear()
            self.texte_mole.setEnabled(True)
            self.texte_volume.setEnabled(True)
        elif id_bouton_choisi == 2:
            self.texte_pression.setEnabled(True)
            self.texte_temperature.setEnabled(True)
            self.texte_mole.setEnabled(False)
            self.texte_mole.clear()
            self.texte_volume.setEnabled(True)
        elif id_bouton_choisi == 3:
            self.texte_pression.setEnabled(True)
            self.texte_temperature.setEnabled(True)
            self.texte_mole.setEnabled(True)
            self.texte_volume.setEnabled(False)
            self.texte_volume.clear()

    def calculer_formule(self, id_bouton_choisi):
        if id_bouton_choisi == 0:
            resultat = float(self.texte_mole)*




if __name__ == "__main__":
    app = QApplication()
    cacl = CalculatriceGaz()
    cacl.show()
    app.exec()
