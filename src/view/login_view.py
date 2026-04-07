import sys

from PyQt5.QtCore import Qt, QSize, pyqtSignal
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QVBoxLayout,
    QLineEdit,
    QPushButton,
    QLabel,
    QMessageBox,
    QFileDialog,
    QHBoxLayout
)


class LoginView(QWidget):
    login_signal = pyqtSignal(str, str)

    def __init__(self):
        super().__init__()
        self.setup_ui()

    
    def setup_ui(self):
        self.setWindowTitle('Вход в систему')
        self.resize(300, 150)

        layout = QVBoxLayout()
        layout.setSpacing(10)

        header = QLabel('Авторизация по сертификату')
        header.setStyleSheet("font-weight: bold; font-size: 14px;")
        layout.addWidget(header, alignment=Qt.AlignmentFlag.AlignCenter)

        path_layout = QHBoxLayout()
        self.path_edit = QLineEdit()
        self.path_edit.setPlaceholderText("Путь к сертификату")
        self.path_edit.setReadOnly(True)
        path_layout.addWidget(self.path_edit)

        self.btn_browse = QPushButton('Обзор...')
        self.btn_browse.clicked.connect(self._show_dialog)
        path_layout.addWidget(self.btn_browse)
        layout.addLayout(path_layout)

        self.password = QLineEdit()
        self.password.setPlaceholderText('Пароль сертификата')
        self.password.setEchoMode(QLineEdit.EchoMode.Password)
        self.password.returnPressed.connect(self._check_input)
        layout.addWidget(self.password)

        self.btn_login = QPushButton('Войти')
        self.btn_login.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_login.clicked.connect(self._check_input)
        layout.addWidget(self.btn_login)

        self.setLayout(layout)

    def _show_dialog(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Выберите файл сертификата",
            "",
            "Certificates (*.p12 *.py);;All Files (*)"
        )

        if file_path:
            self.path_edit.setText(file_path)

    def _check_input(self):
        path = self.path_edit.text()
        password = self.password.text()
        if not path or not password:
            QMessageBox.warning(self, 'Ошибка', 'Необходимо выбрать файл сертификата и ввести пароль')
            return
        self.set_state(True)
        self.login_signal.emit(path, password)

    def set_state(self, is_loading: bool):
        self.btn_browse.setEnabled(not is_loading)
        self.password.setEnabled(not is_loading)
        self.btn_login.setEnabled(not is_loading)
        self.btn_login.setText('Вход...' if is_loading else 'Войти')

    def show_error(self, msg: str):
        self.set_state(False)
        QMessageBox.warning(self, 'Ошибка авторизации: ', msg)
