import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QVBoxLayout, QPushButton, QComboBox, QMessageBox
)
import matplotlib.pyplot as plt


class SalaryCalc(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Расчет расходной части заработной платы")
        self.setGeometry(200, 200, 500, 500)

        self.layout = QVBoxLayout(self)

        # Количество иждивенцев
        self.label_dep = QLabel("Количество иждивенцев (1–10)")
        self.layout.addWidget(self.label_dep)

        self.dep_input = QLineEdit(self)
        self.layout.addWidget(self.dep_input)

        # Фиксированные значения
        self.label_worker = QLabel("Вычет на работника, руб.: 500")
        self.layout.addWidget(self.label_worker)

        self.label_child = QLabel("Вычет на 1 иждивенца, руб.: 1200")
        self.layout.addWidget(self.label_child)

        # Профсоюз
        self.label_union = QLabel("Членство в профсоюзе")
        self.layout.addWidget(self.label_union)

        self.union_box = QComboBox(self)
        self.union_box.addItems(["да", "нет"])
        self.layout.addWidget(self.union_box)

        # Кнопки
        self.btn_ndfl = QPushButton("НДФЛ")
        self.btn_ndfl.clicked.connect(self.calc_ndfl)
        self.layout.addWidget(self.btn_ndfl)

        self.ndfl_result = QLineEdit(self)
        self.layout.addWidget(self.ndfl_result)

        self.btn_union = QPushButton("Профсоюзный взнос")
        self.btn_union.clicked.connect(self.calc_union_fee)
        self.layout.addWidget(self.btn_union)

        self.union_result = QLineEdit(self)
        self.layout.addWidget(self.union_result)

        self.btn_total = QPushButton("Итого удержано")
        self.btn_total.clicked.connect(self.calc_total)
        self.layout.addWidget(self.btn_total)

        self.total_result = QLineEdit(self)
        self.layout.addWidget(self.total_result)

        self.btn_chart = QPushButton("Гистограмма занятости")
        self.btn_chart.clicked.connect(self.show_chart)
        self.layout.addWidget(self.btn_chart)

    def get_dependents(self):
        try:
            dep = int(self.dep_input.text())
            if dep < 1 or dep > 10:
                raise ValueError
            return dep
        except ValueError:
            QMessageBox.warning(self, "Ошибка", "Введите число иждивенцев от 1 до 10")
            return None

    def calc_ndfl(self):
        dep = self.get_dependents()
        if dep is None:
            return

        salary = 28000
        ndfl = (salary - 500 - dep * 1200) * 13 / 100
        self.ndfl_result.setText(f"{ndfl:.2f}")

    def calc_union_fee(self):
        salary = 28000
        if self.union_box.currentText() == "да":
            fee = salary * 1 / 100
        else:
            fee = 0
        self.union_result.setText(f"{fee:.2f}")

    def calc_total(self):
        self.calc_ndfl()
        self.calc_union_fee()

        try:
            ndfl = float(self.ndfl_result.text())
            fee = float(self.union_result.text())
            total = ndfl + fee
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

        names = ["НДФЛ", "Профсоюзный взнос"]
        values = [ndfl, fee]

        plt.bar(names, values)
        plt.title("Структура удержаний")
        plt.ylabel("Сумма, руб.")
        plt.show()


app = QApplication(sys.argv)
window = SalaryCalc()
window.show()
sys.exit(app.exec_())
