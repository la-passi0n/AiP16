import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QLineEdit, QPushButton
from PyQt5.QtCore import Qt


class Converter(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(350, 200)

        layout = QVBoxLayout()
        self.setLayout(layout)

        self.amount = QLineEdit()
        self.amount.setPlaceholderText('Сумма')
        layout.addWidget(self.amount)

        currencies_layout = QHBoxLayout()

        self.from_curr = QComboBox()
        self.from_curr.addItems(['USD', 'EUR', 'RUB'])

        self.to_curr = QComboBox()
        self.to_curr.addItems(['RUB', 'USD', 'EUR'])

        currencies_layout.addWidget(self.from_curr)
        currencies_layout.addWidget(QLabel('→'))
        currencies_layout.addWidget(self.to_curr)
        layout.addLayout(currencies_layout)

        btn = QPushButton('Конвертировать')
        btn.clicked.connect(self.convert)
        layout.addWidget(btn)

        self.result = QLabel('Введите сумму')
        self.result.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.result)

    def convert(self):
        amount = float(self.amount.text())
        from_c = self.from_curr.currentText()
        to_c = self.to_curr.currentText()

        rates = {
            'USD_RUB': 90, 'EUR_RUB': 100, 'USD_EUR': 0.9,
            'RUB_USD': 0.011, 'RUB_EUR': 0.01, 'EUR_USD': 1.1
        }

        key = f"{from_c}_{to_c}"
        rate = rates.get(key, 1.0)
        result = amount * rate

        self.result.setText(f'{amount} {from_c} = {result:.2f} {to_c}')


app = QApplication(sys.argv)
window = Converter()
window.show()
app.exec_()