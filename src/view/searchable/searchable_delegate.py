from PyQt5.QtWidgets import (
    QStyledItemDelegate,
    QComboBox,
    QCompleter,
    QWidget,
    QStyleOptionViewItem
)
from PyQt5.QtCore import Qt, QModelIndex, pyqtSignal, QStringListModel, QEvent, QTimer, QAbstractTableModel

from dtos.vsp import Vsp
from view.request_tabel_model import RequestTableModel


class SearchableComboBoxDelegate(QStyledItemDelegate):
    value_changed = pyqtSignal(QModelIndex, str)
    search_requested = pyqtSignal(str, object)

    def __init__(self, parent=None, items: list[Vsp] | None = None, searchable: bool = True):
        super().__init__(parent)
        self._items = items or []
        self._data = { item.name: item.code for item in self._items } if items else {}
        self._searchable = searchable
        self._current_editor = None
        self._completer_model = QStringListModel()
        self._original_value = ""

        self._debounce_timer = QTimer()
        self._debounce_timer.setSingleShot(True)
        self._debounce_timer.timeout.connect(self._send_search_request)

        self._debounce_ms = 500
        self._pending_query = ""
        self._pending_index = None

    def set_items(self, items: list[Vsp]):
        self._items = items
        self._data = { item.name: item.code for item in self._items }    
        self._completer_model.setStringList(list(self._data.keys()))

        if self._current_editor and isinstance(self._current_editor, QComboBox):
            current_text = self._current_editor.currentText()
            self._current_editor.clear()
            self._current_editor.addItems([item.name for item in self._items])
            
            idx = self._current_editor.findText(current_text)
            if idx >= 0:
                self._current_editor.setCurrentIndex(idx)
            elif current_text:
                self._current_editor.setEditText(current_text)
    
    def createEditor(self, parent: QWidget, option: QStyleOptionViewItem, index: QModelIndex) -> QWidget:
        editor = QComboBox(parent)
        self._current_editor = editor

        self._original_value = index.data(Qt.ItemDataRole.EditRole) or ""

        editor.addItems([item.name for item in self._items])

        editor.setEditable(True)
        editor.setInsertPolicy(QComboBox.NoInsert)
        
        completer = QCompleter(self._completer_model, editor)
        completer.setCaseSensitivity(Qt.CaseSensitivity.CaseInsensitive)
        completer.setFilterMode(Qt.MatchFlag.MatchContains)
        completer.setCompletionMode(QCompleter.CompletionMode.PopupCompletion)
        # completer.setCompletionPrefix("")
        completer.setMaxVisibleItems(25)
        editor.setCompleter(completer)
        editor.installEventFilter(self)
        # editor.lineEdit().textEdited.connect(self._on_text_edited)
        # editor.lineEdit().textEdited.connect(
        #     lambda text: completer.complete() if text else None
        # )

        # editor.lineEdit().textEdited.connect(
        #         lambda text: self._on_text_edited(text, index)
        #     )
 
        current_value = index.data(Qt.ItemDataRole.EditRole)
        if current_value:
            current_index = editor.findText(current_value)
            if current_index >= 0:
                editor.setCurrentIndex(current_index)
            else:
                editor.setEditText(current_value)
        
        editor.editTextChanged.connect(
            lambda text: self._on_text_edited(text, index)
        )

        editor.editTextChanged.connect(lambda text: completer.complete())
    
        return editor

    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.FocusIn:
            obj.completer().complete()
        return super().eventFilter(obj, event)

    def setModelData(self, editor: QWidget, model: QAbstractTableModel, index: QModelIndex):
        """ Сохраняет выбранные данные в модель по заверешению редактирования (потеря фокуса) """
        if isinstance(editor, QComboBox):
            value = editor.currentText().strip()
            value = value if value in self._data else None

            if not value:
                value = self._items[0].name if self._items else ""
            
            if model and value and value != self._original_value:
                model.set_vsp_list(self._items)
                model.setData(index, value, Qt.ItemDataRole.EditRole)
                self.value_changed.emit(index, value)

    def _on_text_edited(self, text: str, index: QModelIndex):
        self._pending_query = text
        self._pending_index = index

        if self._current_editor:
            completer = self._current_editor.completer()
            if completer:
                completer.complete()

        if len(text) >= 3:
            self._debounce_timer.stop()
            self._debounce_timer.start(self._debounce_ms)
        else:
            self._debounce_timer.stop()

    def _send_search_request(self):
        print('Запрос к АПИ: ', self._pending_query)
        if self._pending_query and len(self._pending_query) >= 3:
            self.search_requested.emit(self._pending_query, self._pending_index)
        