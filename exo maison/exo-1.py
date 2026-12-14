import sys, json
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, \
    QHBoxLayout, QComboBox, QFileDialog, QDialog, QToolBar, QStatusBar, QMenuBar, QMenu
from PySide6.QtGui import QAction, QPixmap, QPainter, QPen, QBrush, QColor


class FenetrePrincipale(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestionnaire de tâches")
        self.fenetre = QLabel()
        self.setCentralWidget(self.fenetre)
        self.disposotion = QVBoxLayout()
        self.fenetre.setLayout(self.disposotion)

        self.barre_menue = QMenuBar()
        self.setMenuBar(self.barre_menue)
        self.barre_outils = QToolBar()
        self.addToolBar(self.barre_outils)

        self.texte = QLineEdit()
        self.bouton = QPushButton("afficher")

        self.menu_fichier = QMenu("Fichier")
        self.barre_menue.addMenu(self.menu_fichier)

        self.enregistrer = QAction(text="Enregistrer", parent=self)
        self.nouveau = QAction(text="Nouveau", parent=self)
        self.quitter = QAction(text="Quitter", parent=self)
        self.quitter.triggered.connect(self.quitter_app)

        self.barre_outils.addAction(self.enregistrer)
        self.barre_outils.addAction(self.nouveau)

        self.bouton.clicked.connect(self.action_bouton)

        self.menu_fichier.addAction(self.enregistrer)
        self.menu_fichier.addAction(self.nouveau)
        self.menu_fichier.addAction(self.quitter)
        
        self.disposotion.addWidget(self.texte)
        self.disposotion.addWidget(self.bouton)

    def action_bouton(self):
        message = self.texte.displayText()
        self.fenetre.setText(message)

    def quitter_app(self):
        self.close()


app = QApplication(sys.argv)
fenetre = FenetrePrincipale()
fenetre.show()
app.exec()
