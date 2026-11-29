"""Interfaz PyQt6 para visualizar y exportar un mecanismo de cuatro barras."""

import math
import sys
from pathlib import Path

from PyQt6.QtCore import QLocale, QPointF, Qt
from PyQt6.QtGui import QBrush, QColor, QDoubleValidator, QPainter, QPen
from PyQt6.QtWidgets import (
    QApplication,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)

from mechanism import FourBarLinkage


class MechanismCanvas(QWidget):
    """Dibuja los cuatro eslabones y sus juntas usando QPainter."""

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.linkage = FourBarLinkage(100, 40, 120, 80)
        self.theta2_deg = 0
        self.setMinimumSize(520, 380)
        self.setAutoFillBackground(False)

    def set_state(self, linkage: FourBarLinkage, theta2_deg: int) -> None:
        self.linkage = linkage
        self.theta2_deg = theta2_deg
        self.update()

    def paintEvent(self, event) -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.fillRect(self.rect(), QColor("#1a1a1a"))

        try:
            theta3, theta4, nodes = self.linkage.solve_kinematics(self.theta2_deg)
        except ValueError as error:
            painter.setPen(QColor("#ff8080"))
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, str(error))
            return

        x_values = [point[0] for point in nodes]
        y_values = [point[1] for point in nodes]
        span_x = max(max(x_values) - min(x_values), 1.0)
        span_y = max(max(y_values) - min(y_values), 1.0)
        margin = 48.0
        scale = min(
            max(1.0, self.width() - 2 * margin) / span_x,
            max(1.0, self.height() - 2 * margin) / span_y,
        )
        center_x = self.width() / 2 - scale * (min(x_values) + max(x_values)) / 2
        center_y = self.height() / 2 + scale * (min(y_values) + max(y_values)) / 2

        def to_screen(point: tuple[float, float]) -> QPointF:
            return QPointF(center_x + point[0] * scale, center_y - point[1] * scale)

        A, B, C, D = (to_screen(point) for point in nodes)
        painter.setPen(QPen(QColor("#8b949e"), 5))
        painter.drawLine(A, B)
        painter.setPen(QPen(QColor("#00d7c0"), 5))
        painter.drawLine(A, C)
        painter.drawLine(C, D)
        painter.setPen(QPen(QColor("#ffb454"), 5))
        painter.drawLine(B, D)

        painter.setPen(QPen(QColor("#ff5c7a"), 2))
        painter.setBrush(QBrush(QColor("#ff5c7a")))
        for point in (A, B, C, D):
            painter.drawEllipse(point, 7, 7)

        painter.setPen(QColor("#f0f3f6"))
        for point, label, offset_x, offset_y in (
            (A, "A", -16, 22),
            (B, "B", 10, 22),
            (C, "C", -18, -12),
            (D, "D", 10, -12),
        ):
            painter.drawText(
                QPointF(point.x() + offset_x, point.y() + offset_y), label
            )
        painter.drawText(
            12,
            22,
            f"θ₂ = {self.theta2_deg}°   θ₃ = {theta3:.1f}°   θ₄ = {theta4:.1f}°",
        )


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Simulador cinemático de cuatro barras")
        self.resize(900, 620)
        self.linkage = FourBarLinkage(100, 40, 120, 80)
        self.length_fields: dict[str, QLineEdit] = {}

        central_widget = QWidget()
        main_layout = QVBoxLayout(central_widget)
        controls_layout = QHBoxLayout()
        lengths_layout = QFormLayout()
        self.number_locale = QLocale()
        for name, value in (("L1 (fijo)", 100), ("L2 (manivela)", 40),
                            ("L3 (acoplador)", 120), ("L4 (balancín)", 80)):
            field = QLineEdit(str(value))
            validator = QDoubleValidator(0.000001, 1_000_000, 6, field)
            validator.setLocale(self.number_locale)
            field.setValidator(validator)
            field.editingFinished.connect(self.update_linkage)
            self.length_fields[name.split()[0]] = field
            lengths_layout.addRow(f"{name}:", field)

        controls_layout.addLayout(lengths_layout)
        results_layout = QVBoxLayout()
        self.grashof_label = QLabel()
        self.kutzbach_label = QLabel()
        results_layout.addWidget(self.grashof_label)
        results_layout.addWidget(self.kutzbach_label)
        controls_layout.addLayout(results_layout)
        main_layout.addLayout(controls_layout)

        self.angle_label = QLabel("Ángulo de entrada θ₂: 0°")
        main_layout.addWidget(self.angle_label)
        self.angle_slider = QSlider(Qt.Orientation.Horizontal)
        self.angle_slider.setRange(0, 360)
        self.angle_slider.setTickInterval(30)
        self.angle_slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.angle_slider.valueChanged.connect(self.update_angle)
        main_layout.addWidget(self.angle_slider)

        self.canvas = MechanismCanvas()
        main_layout.addWidget(self.canvas, stretch=1)
        bottom_layout = QHBoxLayout()
        self.status_label = QLabel()
        bottom_layout.addWidget(self.status_label, stretch=1)
        export_button = QPushButton("Exportar Evidencia")
        export_button.clicked.connect(self.export_evidence)
        bottom_layout.addWidget(export_button)
        main_layout.addLayout(bottom_layout)

        self.setCentralWidget(central_widget)
        self.update_linkage()

    def update_linkage(self) -> None:
        try:
            lengths = []
            for name in ("L1", "L2", "L3", "L4"):
                length, valid = self.number_locale.toDouble(self.length_fields[name].text())
                if not valid:
                    raise ValueError(f"El valor de {name} no es un número válido.")
                lengths.append(length)
            if any(not math.isfinite(length) or length <= 0 for length in lengths):
                raise ValueError("Ingresa longitudes positivas y finitas.")
            self.linkage = FourBarLinkage(*lengths)
        except ValueError as error:
            self.status_label.setText(f"Error en las longitudes: {error}")
            return

        self.grashof_label.setText(f"Grashof: {self.linkage.calc_grashof()}")
        self.kutzbach_label.setText(f"Grados de libertad (Kutzbach): {self.linkage.calc_kutzbach()}")
        self.canvas.set_state(self.linkage, self.angle_slider.value())
        self.status_label.clear()

    def update_angle(self, angle: int) -> None:
        self.angle_label.setText(f"Ángulo de entrada θ₂: {angle}°")
        self.canvas.set_state(self.linkage, angle)

    def export_evidence(self) -> None:
        image_path = Path(__file__).resolve().with_name("mecanismo_evidencia.png")
        if self.canvas.grab().save(str(image_path), "PNG"):
            self.status_label.setText(f"Evidencia guardada: {image_path.name}")
        else:
            self.status_label.setText(f"No se pudo guardar la imagen: {image_path}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
