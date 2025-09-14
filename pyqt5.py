# PyQt5 Introduction

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QFont
# from PyQt5.QtGui import QIcon
# from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My cool first GUI")
        # self.setGeometry(x,y,width,height)
        self.setGeometry(700, 300, 500, 500)
        # self.setWindowIcon(QIcon("download.jpg"))
        label = QLabel(self)
        label.setGeometry(0,0,250,250)

        pixmap = QPixmap("download.jpg")
        label.setPixmap(pixmap)

        label.setScaledContents(True)

        label.setGeometry((self.width() - label.width()) // 2,
                          (self.height() - label.height()) // 2,
                          label.width(),
                          label.height())

        # label = QLabel("Hello", self)
        # label.setFont(QFont("Arial", 40))
        # label.setGeometry(0,0,500,100)
        # # We can use color picker to pick the specific color with hexadecimal value
        # # label.setStyleSheet("color:blue;")
        # label.setStyleSheet("color:#262926;"
        #                     "background-color:#55bdbb;"
        #                     "font-weight: bold;"
        #                     "font-style: italic;"
        #                     "text-decoration: underline;")

        # label.setAlignment(Qt.AlignTop) #Alligns Vertically Top
        # label.setAlignment(Qt.AlignBottom)  # Alligns Vertically Bottom
        # label.setAlignment(Qt.AlignVCenter)  # Alligns Vertically Center
        # label.setAlignment(Qt.AlignRight)  # Horizantally Right
        # label.setAlignment(Qt.AlignHCenter)  # Horizantally Center
        # label.setAlignment(Qt.AlignLeft)  # Horizantally Left
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop) # we use both horizantal and vertical together
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom) # center and bottom
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter) # center and center
        # label.setAlignment(Qt.AlignCenter)

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()