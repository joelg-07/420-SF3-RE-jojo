from PIL.ImageQt import QPixmap
from PySide6.QtCore import QSize, QPointF, Qt
from PySide6.QtGui import QColor, QPen, QBrush, QPainter
from PySide6.QtWidgets import QLabel
from fontTools.pens.qtPen import QtPen


class CanevasCiel(QLabel):
    def __init__(self):
        super().__init__()

        self.setFixedSize(QSize(700, 450))
        self.image = QPixmap(700, 450)
        self.setPixmap(self.image)
        self.liste_etoile = [QPointF(100, 150), QPointF(250, 300), QPointF(400, 200)]
        self.taille_etoile = 8
        self.couleur_ligne = QColor("Blue")

    def redessiner(self):
        self.image.fill(QColor("#0b1026"))

        self.painter = QPainter(self.image)
        self.crayon = QPen()
        self.crayon.setStyle(Qt.PenStyle.DashLine)
        self.crayon.setColor(self.couleur_ligne)
        self.painter.setPen(self.crayon)

        for i in self.liste_etoile:
            self.painter.drawLine(int(self.liste_etoile[i].x()),
            int(self.liste_etoile[i].y()),
            int(self.liste_etoile[i-1].x()),
            int(self.liste_etoile[i-1].y()))




        for etoile in self.liste_etoile:
            self.crayon_etoile = QPen()
            self.crayon_etoile.setColor(QColor("white"))
            self.painter.setPen(self.crayon_etoile)
            self.painter.drawPoint(etoile)

        self.painter.end()
        self.setPixmap(self.image)
