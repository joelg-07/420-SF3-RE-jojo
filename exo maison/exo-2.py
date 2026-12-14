import random
import sys, json
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, \
    QHBoxLayout, QComboBox, QFileDialog, QDialog, QToolBar, QStatusBar, QMenuBar, QMenu, QTextEdit, QGraphicsView, \
    QGraphicsScene, QGraphicsPixmapItem, QStyle, QMessageBox
from PySide6.QtGui import QAction, QPixmap, QPainter, QPen, QBrush, QColor
from PySide6.QtCore import QPointF, QRectF, QSize, Qt, QRect


class FenetrePrincipale(QMainWindow):
    def __init__(self):
        super().__init__()

        self.fenetre = QWidget()
        self.setCentralWidget(self.fenetre)
        self.setWindowTitle("Atelier de dessin")
        self.disposition_principale = QVBoxLayout()
        self.fenetre.setLayout(self.disposition_principale)

        self.barre_deroulante = QComboBox()
        self.barre_deroulante.addItem("Rectangle")
        self.barre_deroulante.addItem("Cercle")
        self.disposition_principale.addWidget(self.barre_deroulante)

        self.libelle = QLabel()
        self.libelle.setText(self.barre_deroulante.currentText())
        self.disposition_principale.addWidget(self.libelle)

        self.barre_statut = QStatusBar()
        self.barre_statut.showMessage("Application prête")
        self.setStatusBar(self.barre_statut)

        self.barre_menu = QMenuBar()
        self.menu = QMenu("Fichier")
        self.barre_menu.addMenu(self.menu)
        self.setMenuBar(self.barre_menu)

        self.ouvrir = QAction(text="Ouvrir", parent=self)
        self.ouvrir.setShortcut("Ctrl + O")
        self.ouvrir.triggered.connect(self.ouvrir_fichier)
        self.effacer = QAction(text="Effacer", parent=self)
        self.effacer.setShortcut("Ctrl + E")
        self.effacer.triggered.connect(self.effacer_dessin)
        self.quitter = QAction(text="Quitter", parent=self)
        self.quitter.setShortcut("Ctrl + Q")
        self.quitter.triggered.connect(self.quitter_app)

        self.menu.addAction(self.ouvrir)
        self.menu.addAction(self.effacer)
        self.menu.addAction(self.quitter)

        self.barre_outil = QToolBar()
        self.addToolBar(self.barre_outil)
        self.barre_outil.addAction(self.ouvrir)
        self.barre_outil.addAction(self.effacer)
        self.barre_outil.addAction(self.quitter)

        self.scene = QGraphicsScene()
        self.vue = QGraphicsView()
        self.vue.setScene(self.scene)
        self.disposition_principale.addWidget(self.vue)
        self.scene.setSceneRect(QRect(0, 0, 600, 350))

    def ajouter_rectangle(self, x: int, y: int, hauteur, largeur, couleur):
        self.recantgle_ajoute = QRect(x, y, hauteur, largeur)
        self.crayon = QPen()
        self.crayon.setColor(couleur)
        self.scene.addRect(self.recantgle_ajoute, pen=self.crayon)

    def ajouter_cerle(self, x: int, y: int, hauteur, largeur, couleur):
        self.recantgle_ajoute_c = QRect(x, y, hauteur, largeur)
        self.crayon_c = QPen()
        self.crayon_c.setColor(couleur)
        self.scene.addEllipse(QRect(hauteur, largeur), pen=self.crayon_c)

    def ouvrir_fichier(self):
        self.chemin, self.filtre = QFileDialog.getOpenFileName()
        if self.chemin:
            with open(self.chemin, mode="r", encoding="UTF-8") as file:
                fichier_selctionnne = json.load(file)
                self.titre = fichier_selctionnne["titre"]
                self.liste_forme = []
                for i in fichier_selctionnne["formes"]:
                    self.liste_forme.append(i)

            self.message = QMessageBox.information(self, "Info", "Le fichier a été chargé avec succès !")

            self.dessiner_formes(self.liste_forme)

    def dessiner_formes(self, list):
        for i in self.liste_forme:
            if i == "rectangle":
                x = list[0]["x"]
                y = list[0]["y"]
                largeur = list[0]["largeur"]
                hauteur = list[0]["hauteur"]
                couleur = list[0]["couleur"]
                self.ajouter_rectangle(x, y, hauteur, largeur, couleur)

            elif i == "cercle":
                x = list[1]["x"]
                y = list[1]["y"]
                largeur = list[1]["largeur"]
                hauteur = list[1]["hauteur"]
                couleur = list[1]["couleur"]
                self.ajouter_cerle(x, y, hauteur, largeur, couleur)

    def quitter_app(self):
        self.question = QMessageBox.question(self, "Question", "Voulez-vous vraiment quitter l'application ?",
                                             QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if self.question == QMessageBox.StandardButton.Yes:
            self.close()

    def effacer_dessin(self):
        self.scene.clear()
