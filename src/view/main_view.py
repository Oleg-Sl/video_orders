import pandas as pd
from pathlib import Path

from PyQt5.QtCore import QSize, pyqtSignal
from PyQt5.QtWidgets import (
    QWidget,
    QMainWindow,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QProgressBar,
    QFileDialog,
    QMessageBox,
)

from view.table.order_table_view import OrderTableView
from view.table.order_tabel_model import OrderTableModel


class MainView(QMainWindow):
    load_data_signal = pyqtSignal(Path)
    create_orders_signal = pyqtSignal()

    def __init__(self) -> None:
        super().__init__()
        self.order_model = OrderTableModel()
        self.setup_ui()
        self.table_widget.setup_table_size()    
        self.init_signals()

    def setup_ui(self):
        self.setWindowTitle("Создание заявок на видеоматериалы")
        self.resize(726, 446)
        self.setMinimumSize(QSize(1000, 400))
    
        centralwidget = QWidget()
        self.setCentralWidget(centralwidget)
        vertical_layout = QVBoxLayout(centralwidget)

        file_layout = QHBoxLayout()
        self.label_input_file = QLabel("Файл не выбран")
        self.btn_select_file = QPushButton("Обзор...")
        self.btn_select_file.setFixedWidth(100)

        file_layout.addWidget(self.label_input_file, 1)
        file_layout.addWidget(self.btn_select_file)
        vertical_layout.addLayout(file_layout)
        
        self.table_widget = OrderTableView()
        self.table_widget.setModel(self.order_model)
        vertical_layout.addWidget(self.table_widget)

        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        vertical_layout.addWidget(self.progress_bar)

        self.label_result_file = QLabel("")
        self.label_result_file.setVisible(False)
        vertical_layout.addWidget(self.label_result_file)

        self.btn_create_orders = QPushButton("Создать заявки")
        self.btn_create_orders.setEnabled(False)
        vertical_layout.addWidget(self.btn_create_orders)

    def init_signals(self):
        self.btn_select_file.clicked.connect(self._on_input_file_clicked)
        self.btn_create_orders.clicked.connect(self._on_create_orders_clicked)

    def set_busy_state(self, busy: bool):
        self.btn_select_file.setEnabled(not busy)
        self.btn_create_orders.setEnabled(not busy)
        self.table_widget.setEnabled(not busy)
        self.progress_bar.setVisible(busy)
        if not busy:
            self.progress_bar.setValue(0)

    def enable_create_button(self, enabled: bool):
        self.btn_create_orders.setEnabled(enabled)

    def set_table_data(self, df: pd.DataFrame):
        self.order_model.set_orders(df)

    def set_order_status(self, row_ind: int, status: str):
        self.order_model.set_order_status(row_ind, status)

    def set_order_id(self, row_ind: int, order_id: str):
        self.order_model.set_order_id(row_ind, order_id)

    def update_progress(self, progress: int = 0):
        self.progress_bar.setValue(progress)

    def show_error(self, msg: str):
        QMessageBox.warning(self, 'Ошибка', msg)
    
    def show_result(self, path: Path):
        self.label_result_file.setText(f"Результат сохранен: {path.name}")
        self.label_result_file.setVisible(True)

    def _on_input_file_clicked(self):
        source_file = QFileDialog.getOpenFileName(self, "Выберите файл", "", "Excel Files (*.xlsx)")[0]
        if source_file:
            path = Path(source_file)
            self.label_input_file.setText(path.name)
            self.load_data_signal.emit(path)

    def _on_create_orders_clicked(self):
        self.create_orders_signal.emit()
