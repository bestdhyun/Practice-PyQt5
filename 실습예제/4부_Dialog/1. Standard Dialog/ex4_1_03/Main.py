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
        self.idpass = {'AXQ1000': '123456', 'AXQ1001': '123456', 'AXQ1002': '123456', 'AXQ1003': '123456','AXQ1004': '123456'}
        self.msg = ''
        self.btnOK.clicked.connect(self.Confirm_Password)
        self.btnChange.clicked.connect(self.Change_Password)

    def Confirm_Password(self):
        if not self.Check_Validation():
            return
        if self.linID.text() not in self.idpass:
            self.msg = '존재하지 않는 아이디 입니다'
            self.showWarningMsg(self.msg)
        elif self.idpass[self.linID.text()] != self.linPass.text():
            self.msg = '비밀번호가 틀렸습니다'
            self.showWarningMsg(self.msg)
        else:
            self.msg = '인증되었습니다'
            self.showInfoMsg(self.msg)

    def Change_Password(self):
        if not self.Check_Validation():
            return
        if self.linID.text() not in self.idpass:
            self.msg = '존재하지 않는 아이디 입니다'
            self.showWarningMsg(self.msg)
        else:
            self.msg = '비밀번호를 변경하시겠습니까?'
            if self.showQuestionMsg(self.msg):
                self.idpass[self.linID.text()] = self.linPass.text()
                self.msg = f'비밀번호 변경 : [{self.linPass.text()}]'
                self.showInfoMsg(self.msg)
            else: pass
            

    def Check_Validation(self):
        for wid in self.findChildren(QLineEdit):
            if not wid.hasAcceptableInput():
                item = self.formLayout.labelForField(wid).text()
                self.msg = f'{item}를 입력해 주세요'
                self.showCriticalMsg(self.msg)
                return False
            else:
                self.msg = '유효한 데이터 입니다'
        return True

    def showCriticalMsg(self, msg):
        # property-based API를 이용하여 작성
        msgbox = QMessageBox()
        msgbox.setWindowTitle("critical")
        msgbox.setText(msg)
        msgbox.setIcon(QMessageBox.Critical)

        r = msgbox.exec()

    def showInfoMsg(self, msg):
        # property-based API를 이용하여 작성
        msgbox = QMessageBox()
        msgbox.setWindowTitle("information")
        msgbox.setText(msg)
        msgbox.setStandardButtons(QMessageBox.Ok | QMessageBox.Cancel)
        msgbox.setDefaultButton(QMessageBox.Ok)
        msgbox.setIcon(QMessageBox.Information)
        r = msgbox.exec()

    def showQuestionMsg(self, msg):
        # property-based API를 이용하여 작성
        msgbox = QMessageBox()
        msgbox.setWindowTitle("question")
        msgbox.setText(msg)
        msgbox.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        msgbox.setDefaultButton(QMessageBox.Yes)
        msgbox.setIcon(QMessageBox.Question)
        r = msgbox.exec()
        if r == QMessageBox.Yes:
            return 1
        else:
            return 0

    def showWarningMsg(self, msg):
        # property-based API를 이용하여 작성
        msgbox = QMessageBox()
        msgbox.setWindowTitle("warning")
        msgbox.setText(msg)
        msgbox.setStandardButtons(QMessageBox.Retry | QMessageBox.Ignore)
        msgbox.setDefaultButton(QMessageBox.Retry)
        msgbox.setIcon(QMessageBox.Warning)
        r = msgbox.exec()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
