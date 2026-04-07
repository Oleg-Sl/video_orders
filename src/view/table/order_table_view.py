from PyQt5.QtWidgets import QWidget, QTableView, QHeaderView


class OrderTableView(QTableView):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)

    def setup_table_size(self):
        horizontal_header = self.horizontalHeader()
        if horizontal_header is not None:
            horizontal_header.setMinimumHeight(30)
            horizontal_header.setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)
            horizontal_header.setStretchLastSection(False)
            horizontal_header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
            horizontal_header.setSectionResizeMode(7, QHeaderView.ResizeMode.ResizeToContents)
            horizontal_header.setSectionResizeMode(8, QHeaderView.ResizeMode.ResizeToContents)
            horizontal_header.setMinimumSectionSize(100)
