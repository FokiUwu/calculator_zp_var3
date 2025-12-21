import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QVBoxLayout, QPushButton, QComboBox, QMessageBox
)
from PyQt5.QtCore import Qt
import matplotlib.pyplot as plt


class SalaryCalc(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

        # Тарифная сетка
        self.tariff_grid = {
            1: 1.00,
            2: 1.30,
            3: 1.55,
            4: 1.85
        }

    def initUI(self):
        self.setWindowTitle("Расчет расходной части заработной платы")
        self.setFixedSize(420, 580)

        self.setStyleSheet("""
            QWidget { font-size: 14px; }
            QLabel#title {
                font-size: 18px;
                font-weight: bold;
            }
            QLineEdit, QComboBox {
                padding: 6px;
            }
            QPushButton {
                padding: 8px;
                font-weight: bold;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setSpacing(10)

        title = QLabel("Расчет удержаний из заработной платы")
        title.setObjectName("title")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Тарифный разряд
        layout.addWidget(QLabel("Тарифный разряд:"))
        self.tariff_box = QComboBox()
        self.tariff_box.addItems(["1", "2", "3", "4"])
        layout.addWidget(self.tariff_box)

        # Иждивенцы
        layout.addWidget(QLabel("Количество иждивенцев (0–10):"))
        self.dep_input = QLineEdit()
        self.dep_input.setPlaceholderText("Введите число")
        layout.addWidget(self.dep_input)

        # Вычеты
        layout.addWidget(QLabel("Вычет на работника: 500 руб."))
        layout.addWidget(QLabel("Вычет на 1 иждивенца: 1200 руб."))

        # Профсоюз
        layout.addWidget(QLabel("Членство в профсоюзе:"))
        self.union_box = QComboBox()
        self.union_box.addItems(["да", "нет"])
        layout.addWidget(self.union_box)

        # НДФЛ
        self.btn_ndfl = QPushButton("Рассчитать НДФЛ")
        self.btn_ndfl.clicked.connect(self.calc_ndfl)
        layout.addWidget(self.btn_ndfl)

        self.ndfl_result = QLineEdit()
        self.ndfl_result.setReadOnly(True)
        layout.addWidget(self.ndfl_result)

        # Профсоюзный взнос
        self.btn_union = QPushButton("Рассчитать профсоюзный взнос")
        self.btn_union.clicked.connect(self.calc_union_fee)
        layout.addWidget(self.btn_union)

        self.union_result = QLineEdit()
        self.union_result.setReadOnly(True)
        layout.addWidget(self.union_result)

        # Итого
        self.btn_total = QPushButton("Итого удержано")
        self.btn_total.clicked.connect(self.calc_total)
        layout.addWidget(self.btn_total)

        self.total_result = QLineEdit()
        self.total_result.setReadOnly(True)
        layout.addWidget(self.total_result)

        # Гистограмма
        self.btn_chart = QPushButton("Гистограмма удержаний")
        self.btn_chart.clicked.connect(self.show_chart)
        layout.addWidget(self.btn_chart)

    def get_dependents(self):
        try:
            dep = int(self.dep_input.text())
            if not 0 <= dep <= 10:
                raise ValueError
            return dep
        except ValueError:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите количество иждивенцев от 0 до 10"
            )
            return None
    def get_salary(self):
        base_salary = 28000
        grade = int(self.tariff_box.currentText())
        coef = self.tariff_grid[grade]
        return base_salary * coef

    def calc_ndfl(self):
        dep = self.get_dependents()
        if dep is None:
            return

        salary = self.get_salary()
        ndfl = (salary - 500 - dep * 1200) * 13 / 100
        self.ndfl_result.setText(f"{ndfl:.2f}")

    def calc_union_fee(self):
        salary = self.get_salary()
        fee = salary * 0.01 if self.union_box.currentText() == "да" else 0
        self.union_result.setText(f"{fee:.2f}")

    def calc_total(self):
        self.calc_ndfl()
        self.calc_union_fee()

        try:
            total = float(self.ndfl_result.text()) + float(self.union_result.text())
            self.total_result.setText(f"{total:.2f}")
        except ValueError:
            pass

    def show_chart(self):
        try:
            ndfl = float(self.ndfl_result.text())
            fee = float(self.union_result.text())
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Сначала выполните расчёты")
            return

        plt.bar(["НДФЛ", "Профсоюзный взнос"], [ndfl, fee])
        plt.title("Структура удержаний")
        plt.ylabel("Сумма, руб.")
        plt.show()


app = QApplication(sys.argv)
window = SalaryCalc()
window.show()
sys.exit(app.exec_())
