import sys, subprocess
from PyQt5.QtWidgets import *

GUI_FILE_NAME = 'gui'
subprocess.run([
    sys.executable,          
    '-m', 'PyQt5.uic.pyuic', 
    '-x', f'{GUI_FILE_NAME}.ui', 
    '-o', f'{GUI_FILE_NAME}.py'
])
from gui import Ui_MainWindow


class Form(QMainWindow, Ui_MainWindow):
    ref = {0 : 'background-color: blue', 1 : 'background-color: red', 2 : 'background-color: green'}
    ref2 = ['OFF', 'ON']
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.cnt = 0
        self.btnPush.clicked.connect(self.btnPush_Clicked)
        self.btnToggle.toggled.connect(self.btnToggle_Toggled)
        self.lblState.setStyleSheet('background-color: red')

    def btnPush_Clicked(self):
        self.cnt += 1
        self.lblColor.setStyleSheet(Form.ref[self.cnt % 3])

    def btnToggle_Toggled(self, state):
        self.lblState.setStyleSheet(Form.ref[state + 1])
        self.btnToggle.setText(Form.ref2[state])


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
