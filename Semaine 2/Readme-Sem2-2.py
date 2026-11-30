from PySide6.QtWidgets import QMainWindow, QApplication, QToolBar, QLabel, QStatusBar, QPushButton, QMenuBar, QMenu, \
    QWidget, QVBoxLayout, QDialog
from PySide6.QtGui import QAction, QPixmap, QIcon, QMovie


class Gif(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Lecteur de GIFs")
        self.fenetre = QWidget()
        self.dispotition = QVBoxLayout()
        self.setCentralWidget(self.fenetre)

        self.icone = QIcon(QPixmap("stop.png"))
        self.action_jouer = QAction(text="jouer", icon=self.icone, parent=self)
        self.action_jouer.triggered.connect(self.jouer)





    def jouer(self):
        self.gif = QLabel()
        self.image_bouger = QMovie("sup.gif")
        self.image_bouger.start()
        self.gif.setMovie(self.image_bouger)

        self.centralWidget()