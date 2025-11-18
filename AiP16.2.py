import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QListWidget, QLineEdit, QPushButton, QLabel


class TodoList(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Список дел')
        self.setFixedSize(300, 400)

        layout = QVBoxLayout()
        self.setLayout(layout)

        self.input = QLineEdit()
        self.input.setPlaceholderText('Новая задача...')
        self.input.returnPressed.connect(self.add_task)
        layout.addWidget(self.input)

        btn_layout = QVBoxLayout()

        add_btn = QPushButton('➕ Добавить')
        add_btn.clicked.connect(self.add_task)
        btn_layout.addWidget(add_btn)

        remove_btn = QPushButton('❌ Удалить')
        remove_btn.clicked.connect(self.remove_task)
        btn_layout.addWidget(remove_btn)

        layout.addLayout(btn_layout)

        self.list = QListWidget()
        layout.addWidget(self.list)

        self.counter = QLabel('Задач: 0')
        layout.addWidget(self.counter)

    def add_task(self):
        text = self.input.text().strip()
        if text:
            self.list.addItem(text)
            self.input.clear()
            self.counter.setText(f'Задач: {self.list.count()}')

    def remove_task(self):
        row = self.list.currentRow()
        if row >= 0:
            self.list.takeItem(row)
            self.counter.setText(f'Задач: {self.list.count()}')


app = QApplication(sys.argv)
window = TodoList()
window.show()
app.exec_()