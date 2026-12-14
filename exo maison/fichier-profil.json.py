import sys, json
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, \
    QHBoxLayout, QComboBox, QFileDialog, QDialog, QToolBar, QStatusBar, QMenuBar, QMenu
from PySide6.QtGui import QAction, QPixmap, QPainter, QPen, QBrush, QColor

class FenetrePrincipale(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestionnaire de profils")
        self.fenetre_centrale = QWidget()
        self.setCentralWidget(self.fenetre_centrale)
        self.disposition = QVBoxLayout()
        self.fenetre_centrale.setLayout(self.disposition)

        self.barre_statut = QStatusBar()
        self.barre_statut.showMessage("Application prête")
        self.setStatusBar(self.barre_statut)

        self.libelle = QLabel("Aucun profil chargé")
        self.disposition.addWidget(self.libelle)

        self.bouton = QPushButton("Charger un profil")
        self.bouton.clicked.connect(self.charger_profil)
        self.disposition.addWidget(self.bouton)

    def charger_profil(self):

        self.fichier = QFileDialog.getOpenFileName()
        self.chemin_fichier = self.fichier[0]
        self.filtre_fichier = self.fichier[1]
        if self.filtre_fichier:
            with open(self.chemin_fichier,mode="r", encoding="UTF-8") as file:
                self.fichier_afficher = json.load(file)

        dialogue = DialogueProfil(self.fichier_afficher)
        dialogue.exec()

class DialogueProfil(QDialog):
    def __init__(self, fichier_afficher):
        super().__init__()

        self.setWindowTitle("Informations du profil")
        self.disposition_secondaire = QVBoxLayout()
        self.setLayout(self.disposition_secondaire)


        self.fichier_afficher = fichier_afficher
        self.nom = self.fichier_afficher["nom"]
        self.age = self.fichier_afficher["age"]
        self.ville = self.fichier_afficher["ville"]

        self.label_nom = QLabel(f"Nom : {self.nom}")
        self.label_age = QLabel(f"Âge : {self.age}")
        self.label_ville = QLabel(f"Ville : {self.ville}")

        self.disposition_secondaire.addWidget(self.label_nom)
        self.disposition_secondaire.addWidget(self.label_age)
        self.disposition_secondaire.addWidget(self.label_ville)

        self.bouton_fermer = QPushButton("Fermer")
        self.bouton_fermer.clicked.connect(self.close())




































