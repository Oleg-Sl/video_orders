from PyQt5.QtWidgets import QStyleOptionViewItem, QStyledItemDelegate, QPushButton, QStyleOptionButton, QApplication, QStyle, QWidget
from PyQt5.QtCore import Qt, QModelIndex, QRect, pyqtSignal, QSize, QRect
from PyQt5.QtGui import QPainter


class ButtonDelegate(QStyledItemDelegate):
    button_clicked = pyqtSignal(int, int)
    
    def __init__(self, parent=None, button_text: str = "Действие"):
        super().__init__(parent)
        self._button_text = button_text
        self._pressed_index = None

    def paint(self, painter: QPainter | None, option: QStyleOptionViewItem, index: QModelIndex) -> None:
        btn = QStyleOptionButton()

        self.rect_button = QRect(
            0,
            0,
            option.rect.right(),
            option.rect.bottom(),
        )
        button = QPushButton('Создать')
        btn.initFrom(button)
        btn.rect = self.rect_button

        painter.save()
        option.widget.style().drawControl(QStyle.ControlElement.CE_PushButton, btn, painter)
        painter.restore()

    # def paint(self, painter: QPainter | None, option: QStyleOptionViewItem, index: QModelIndex) -> None:
    #     btn = QStyleOptionButton()
    #     # btn.styleObject
    #     # btn.setStyleSheet("QPushButton {background-color: rgb(51,122,183); color: White; border-radius: 4px;}"
    #     #                    "QPushButton:pressed {background-color:rgb(31,101,163) ; }")
    #     btn.rect = option.rect.adjusted(2, 2, -2, -2)
    #     # btn.rect = QRect(10, 0, 30, 30)
    #     btn.text = "Создать"
    

    #     btn.state = QStyle.StateFlag.State_Enabled

    #     if option.state & QStyle.StateFlag.State_MouseOver:
    #         btn.state |= QStyle.StateFlag.State_MouseOver

    #     if self._pressed_index == index:
    #         btn.state |= QStyle.StateFlag.State_Sunken

    #     option.widget.style().drawControl(QStyle.ControlElement.CE_PushButton, btn, painter)


    # def createEditor(self, parent: QWidget | None, option: QStyleOptionViewItem, index: QModelIndex) -> QWidget | None:
    #     combo = QPushButton('Создать', parent)
    #     # return super().createEditor(parent, option, index)
    #     return combo
    # def paint(self, painter: QPainter, option, index: QModelIndex):
    #     button_option = QStyleOptionButton()
    #     button_option.rect = option.rect
    #     button_option.text = self._button_text
    #     button_option.state = QStyle.StateFlag.State_Enabled
        
    #     if option.state & QStyle.StateFlag.State_Selected:
    #         button_option.state |= QStyle.StateFlag.State_Selected
        
    #     QApplication.style().drawControl(QStyle.ControlElement.CE_PushButton, button_option, painter)
    
    # def editorEvent(self, event, model, option, index):
    #     if event.type() == event.MouseButtonRelease:
    #         if option.rect.contains(event.pos()):
    #             self.button_clicked.emit(index.row(), index.column())
    #             return True
    #     return False
    
    # def sizeHint(self, option, index):
    #     return QSize(100, 30)
