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

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.disp = '0'
        self.btnGroupDisp.buttonClicked.connect(self.btnGroupDisp_Clicked)
        self.btnGroupOp.buttonClicked.connect(self.btnGroupOp_Clicked)

    def btnGroupOp_Clicked(self, arg):
        if arg.text() == '<-':
            if len(self.disp) == 1:
                self.disp = '0'
                self.lblDisp.setText(self.disp)
            else:
                self.disp = self.disp[:-1]
                self.lblDisp.setText(self.disp)
        elif arg.text() == 'C':
            self.disp = '0'
            self.lblDisp.setText(self.disp)
        elif arg.text() == '=':
            try:
                self.lblDisp.setText(str(eval(self.lblDisp.text())))
                self.disp = self.lblDisp.text()
            except Exception as e:
                self.lblDisp.setText(type(e).__name__)

    def btnGroupDisp_Clicked(self, arg):
        if self.lblDisp.text() == '0':
            self.disp = arg.text()
        else:
            self.disp += arg.text()
        
        self.lblDisp.setText(self.disp)
        

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
