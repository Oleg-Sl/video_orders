import pandas as pd
from typing import Any

from PyQt5.QtCore import QAbstractTableModel, QModelIndex, Qt, QVariant
from PyQt5.QtGui import QBrush, QColor


class OrderTableModel(QAbstractTableModel):

    order_status_map = {
        'pending': 'Не создана',
        'processing': '🔄 Создается',
        'completed': '✅ Создана',
        'error': '❌ Ошибка',
    }

    color_order_status_map = {
        order_status_map['pending']: QColor(Qt.GlobalColor.white),
        order_status_map['processing']: QColor(Qt.GlobalColor.blue),
        order_status_map['completed']: QColor(Qt.GlobalColor.green),
        order_status_map['error']: QColor(Qt.GlobalColor.red),
    }

    def __init__(self):
        super().__init__()

        self._data: pd.DataFrame = pd.DataFrame()
        self._headers = ["ТБ", "ГОСБ", "Дата", "Место", "Окно", "ID камеры", "Детализация по запросу", "Статус", "ID заявки"]

    def data(self, index: QModelIndex, role: int = Qt.ItemDataRole.DisplayRole) -> Any:
        row = self._data.iloc[index.row()]
        column = self._headers[index.column()]

        # if column == len(self._headers) - 1 and role == Qt.ItemDataRole.DisplayRole:
        #     return ""

        if role == Qt.ItemDataRole.DisplayRole and column != '':
            return row[column]

        if role == Qt.ItemDataRole.ToolTipRole and column != '':
            return row[column]

        if role == Qt.ItemDataRole.BackgroundRole:
            color = self.color_order_status_map.get(row["Статус"], QColor(Qt.GlobalColor.gray))
            color.setAlpha(25)
            return QBrush(color)

        return QVariant()

    def rowCount(self, parent: QModelIndex = QModelIndex()) -> int:
        return self._data.shape[0]

    def columnCount(self, parent: QModelIndex = QModelIndex()) -> int:
        return len(self._headers)

    def setData(self, index: QModelIndex, value: Any, role: int = Qt.ItemDataRole.EditRole) -> bool:
        if role == Qt.ItemDataRole.EditRole:
            self._data.iloc[index.row(), index.column()] = value
            self.dataChanged.emit(index, index)
        return True

    def headerData(self, section: int, orientation: Qt.Orientation, role: int = Qt.ItemDataRole.DisplayRole) -> Any:
        if orientation == Qt.Orientation.Horizontal and role == Qt.ItemDataRole.DisplayRole:
            return self._headers[section]
        return QVariant

    def set_orders(self, df: pd.DataFrame):
        self.beginResetModel()
        self._data = df.copy()
        self._data['Статус'] = self.order_status_map.get('pending')
        self._data['ID заявки'] = ''
        self.endResetModel()

    def set_order_status(self, row_ind: int, status: str):
        col_ind = self._headers.index("Статус")
        self.beginResetModel()
        self._data.iloc[row_ind, col_ind] = self.order_status_map.get(status)
        self.endResetModel()

    def set_order_id(self, row_ind: int, order_id: str):
        col_ind = self._headers.index("ID заявки")
        self.beginResetModel()
        self._data.iloc[row_ind, col_ind] = order_id
        self.endResetModel()

    # def block_creating_order(self, row_ind: int, disabled: bool):
    #     pass
