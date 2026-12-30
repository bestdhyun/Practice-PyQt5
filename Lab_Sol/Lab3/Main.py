import sys, subprocess
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

GUI_FILE_NAME = 'gui'
subprocess.run([
    sys.executable,          
    '-m', 'PyQt5.uic.pyuic', 
    '-x', f'{GUI_FILE_NAME}.ui', 
    '-o', f'{GUI_FILE_NAME}.py'
])
from gui import Ui_MainWindow


class Form(QMainWindow, Ui_MainWindow):

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.btnOpen.clicked.connect(self.openFile)

    def openFile(self):
        show_filter = "bmp(*.bmp);;JPEG(*.jpg;*.jpeg);;GIF(*.gif);;PNG(*.png);;ICO(*.ico)"
        init_filter = "JPEG(*.jpg;*.jpeg)"
        filepath, filter_type = QFileDialog.getOpenFileName(filter=show_filter, initialFilter=init_filter)
        print(filepath, filter_type)
    
        if filepath:
            pixmap = QPixmap(filepath)
            self.lblImage.setPixmap(pixmap)
            self.lblImage.resize(pixmap.size())
            self.setWindowTitle(QFileInfo(filepath).fileName().split('.')[0])
        else: return

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
