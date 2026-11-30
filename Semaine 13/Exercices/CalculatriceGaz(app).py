from PySide6.QtWidgets import QMainWindow, QApplication, QToolBar, QLabel, QStatusBar, QPushButton, QMenuBar, QMenu, \
    QWidget, QVBoxLayout, QGridLayout, QDialog, QRadioButton, QButtonGroup, QLineEdit, QGroupBox
from PySide6.QtGui import QAction, QPixmap, QIcon, QMovie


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

        # self.groupe_boutons = QButtonGroup()
        # self.disposition_gr_bouton = QVBoxLayout()
        # self.disposition_gr_bouton.addWidget(self.bouton_pression)
        # self.disposition_gr_bouton.addWidget(self.bouton_temperature)
        # self.disposition_gr_bouton.addWidget(self.bouton_mole)
        # self.disposition_gr_bouton.addWidget(self.bouton_mole)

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

if __name__ =="__main__" :
    app = QApplication()
    cacl = CalculatriceGaz()
    cacl.show()
    app.exec()






