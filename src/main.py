import sys
import time
import pandas as pd

from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QThread

from view.main_view import MainView
from view.login_view import LoginView
from presenter.presenter import OrdersPresenter
from model.order_service import OrderService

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

def main():
    app = QApplication(sys.argv)
    view = MainView()
    login = LoginView()
    model = OrderService()
    
    worker_thread = QThread()
    model.moveToThread(worker_thread)

    presenter = OrdersPresenter(view, login, model)
    worker_thread.start()
    presenter.run()

    exit_code = app.exec_()
    worker_thread.quit()
    worker_thread.wait()
    sys.exit(exit_code)

if __name__ == '__main__':
    main()
