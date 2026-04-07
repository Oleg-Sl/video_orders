import time
import pandas as pd
from pathlib import Path

from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot


data = {
    'ТБ': ['ТБ-01', 'ТБ-02', 'ТБ-03', 'ТБ-01', 'ТБ-02', 'ТБ-03', 'ТБ-01', 'ТБ-02', 'ТБ-03', 'ТБ-01'],
    'ГОСБ': ['ГОСБ-001', 'ГОСБ-002', 'ГОСБ-003', 'ГОСБ-001', 'ГОСБ-002', 'ГОСБ-003', 'ГОСБ-001', 'ГОСБ-002', 'ГОСБ-003', 'ГОСБ-001'],
    'Дата': ['2024-03-01', '2024-03-01', '2024-03-01', '2024-03-02', '2024-03-02', '2024-03-02', '2024-03-03', '2024-03-03', '2024-03-03', '2024-03-04'],
    'Место': ['Склад', 'Офис', 'КПП', 'Склад', 'Офис', 'КПП', 'Склад', 'Офис', 'КПП', 'Склад'],
    'Окно': ['Утро', 'День', 'Вечер', 'Утро', 'День', 'Вечер', 'Утро', 'День', 'Вечер', 'Утро'],
    'ID камеры': ['CAM-001', 'CAM-002', 'CAM-003', 'CAM-001', 'CAM-002', 'CAM-003', 'CAM-001', 'CAM-002', 'CAM-003', 'CAM-001'],
    'Детализация по запросу': ['Да', 'Нет', 'Да', 'Нет', 'Да', 'Нет', 'Да', 'Нет', 'Да', 'Нет']
}

df = pd.DataFrame(data)


class OrderService(QObject):
    auth_success_signal = pyqtSignal()
    auth_error_signal = pyqtSignal(str)

    data_loaded_signal = pyqtSignal(pd.DataFrame)
    progress_changed_signal = pyqtSignal(int)
    order_status_updated_signal = pyqtSignal(int, str)
    order_created_signal = pyqtSignal(int, str)
    create_orders_finished_signal = pyqtSignal(Path)

    def __init__(self):
        super().__init__()

    def is_auth(self) -> bool:
        return True

    def authenticate(self, path, password):
        time.sleep(1)
        if password == 'pass':
            self.auth_success_signal.emit()
        else:
            self.auth_error_signal.emit("Неверный пароль")

    @pyqtSlot(Path)
    def load_data(self, path: Path):
        time.sleep(5)
        self.data_loaded_signal.emit(df)
        time.sleep(2)
        self.progress_changed_signal.emit(25)
        time.sleep(2)
        self.order_status_updated_signal.emit(2, 'pending')
        self.progress_changed_signal.emit(55)
        time.sleep(2)
        self.order_status_updated_signal.emit(3, 'completed')
        self.progress_changed_signal.emit(75)
        time.sleep(2)
        self.order_status_updated_signal.emit(4, 'error')
        self.progress_changed_signal.emit(95)
        time.sleep(2)
        self.order_created_signal.emit(3, '3DG9A88')

    @pyqtSlot()
    def create_orders(self):
        self.progress_changed_signal.emit(25)
        time.sleep(2)
        self.progress_changed_signal.emit(50)
        time.sleep(2)
        self.progress_changed_signal.emit(75)
        time.sleep(2)
        self.progress_changed_signal.emit(95)
        self.create_orders_finished_signal.emit(Path('result.xlsx'))

    def validate_data(self, path: Path) -> bool:
        return True
