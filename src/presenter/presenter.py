import pandas as pd
from pathlib import Path

from PyQt5.QtCore import QObject, pyqtSignal

from view.main_view import MainView
from view.login_view import LoginView
from model.order_service import OrderService


class OrdersPresenter(QObject):
    request_data_load_signal = pyqtSignal(Path)
    request_order_creation_signal = pyqtSignal()


    def __init__(self, main_view: MainView, login_widget: LoginView, model: OrderService):
        super().__init__()
        self.main_view = main_view
        self.login_widget = login_widget
        self.model = model
        self.current_path = None

        self.init_signals()

    def init_signals(self):
        self.login_widget.login_signal.connect(self._on_login_clicked)
        self.model.auth_success_signal.connect(self._on_auth_success)
        self.model.auth_error_signal.connect(self._on_auth_error)

        self.main_view.load_data_signal.connect(self._on_handle_file_clicked)
        self.main_view.create_orders_signal.connect(self._on_create_orders_clicked)

        self.model.data_loaded_signal.connect(self._on_data_loaded)
        self.model.progress_changed_signal.connect(self._on_progress_updated)
        self.model.order_status_updated_signal.connect(self._on_status_changed)
        self.model.order_created_signal.connect(self._on_order_created)

        self.model.create_orders_finished_signal.connect(self._on_create_orders_finished)

        self.request_data_load_signal.connect(self.model.load_data)
        self.request_order_creation_signal.connect(self.model.create_orders)

    def run(self):
        is_auth = self.model.is_auth()

        if is_auth:
            self.main_view.show()
        else:
            self.login_widget.show()

    def _on_login_clicked(self, path: str, password: str):
        self.login_widget.set_state(True)
        self.model.authenticate(path, password)

    def _on_auth_success(self):
        self.login_widget.close()
        self.main_view.show()
    
    def _on_auth_error(self, msg: str):
        self.login_widget.show_error(msg)

    def _on_handle_file_clicked(self, path: Path):
        if self.model.validate_data(path):
            self.current_path = path
            # self.model.load_data(path)
            self.request_data_load_signal.emit(path)
            self.main_view.enable_create_button(False)
        else:
            self.main_view.show_error("Файл не прошел валидацию (неверные колонки)")
            self.main_view.enable_create_button(False)

    def _on_create_orders_clicked(self):
        self.main_view.set_busy_state(True)
        self.request_order_creation_signal.emit()

    def _on_data_loaded(self, df: pd.DataFrame):
        self.main_view.set_table_data(df)
        self.main_view.enable_create_button(True)

    def _on_progress_updated(self, progress: int):
        self.main_view.update_progress(progress)

    def _on_status_changed(self, row_ind: int, status: str):
        self.main_view.set_order_status(row_ind, status)

    def _on_order_created(self, row_ind: int, order_id: str):
        self.main_view.set_order_id(row_ind, order_id)

    def _on_create_orders_finished(self, path: Path):
        self.main_view.set_busy_state(False)
        self.main_view.show_result(path)
