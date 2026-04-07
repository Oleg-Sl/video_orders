import pandas as pd
from abc import ABC, abstractmethod


class IMainView(ABC):
    @abstractmethod
    def display_orders_table(self, df: pd.DataFrame):
        ...
    
    @abstractmethod
    def set_order_status(self, ind: int, status: int):
        ...

    @abstractmethod
    def set_order_places(self, ind: int, places: list):
        ...

    @abstractmethod
    def set_order_result_number(self, ind: int, result_number: str):
        ...

    @abstractmethod
    def show_progress(self, progress: int):
        ...

    @abstractmethod
    def block_creating_order(self, block: bool):
        ...

    @abstractmethod
    def block_creating_orders(self, disabled: bool):
        ...
