"""
Proyecto Final: Análisis y Diseño de Mecanismo Articulado (4 Barras)
Autor: José Carlos Ordoñez Bravo
Fecha: Noviembre 2026
Descripción: Simulador cinemático de un mecanismo de 4 barras (Manivela-Balancín)
             utilizando PyQt6. Cumple con los requisitos de la Unidad 3.
Nota: Este código es propiedad intelectual del autor. Su uso no autorizado está restringido.
"""

import sys
import math
from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)
from PyQt6.QtCore import Qt, QTimer, QPointF, QRect
from PyQt6.QtGui import QImage, QPainter, QPen, QBrush, QColor, QFont

from mechanism import FourBarLinkage


class FourBarSimulator(QWidget):
    def __init__(self):
        super().__init__()
        # --- Parámetros Geométricos (Longitudes en mm/pixeles) ---
        self.L1 = 100  # Eslabón fijo (Bastidor)
        self.L2 = 40   # Eslabón 2 (Manivela - Entrada)
        self.L3 = 120  # Eslabón 3 (Acoplador)
        self.L4 = 80   # Eslabón 4 (Balancín - Salida)
        self.linkage = FourBarLinkage(self.L1, self.L2, self.L3, self.L4)
        self.design_valid = True
        
        # --- Estado Cinemático ---
        self.theta2 = 0.0  # Ángulo de la manivela en radianes
        self.speed = 0.05  # Velocidad de animación
        
        # --- Configuración de la Interfaz ---
        self.setMinimumSize(600, 500)
        self.setStyleSheet("background-color: #1a1a1a;") # Esquema oscuro
        
        # Temporizador para la animación
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_kinematics)
        self.timer.start(30) # ~33 FPS

    def update_kinematics(self):
        """Actualiza el ángulo de la manivela y redibuja el mecanismo."""
        self.theta2 += self.speed
        if self.theta2 > 2 * math.pi:
            self.theta2 -= 2 * math.pi
        self.update() # Llama a paintEvent

    def solve_4bar(self, theta2):
        """Resuelve la cinemática de posición del mecanismo de 4 barras."""
        _, _, nodes = self.linkage.solve_kinematics(math.degrees(theta2))
        return tuple(
            QPointF(150 + x, 300 - y)
            for x, y in nodes
        )

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        if not self.design_valid:
            painter.setPen(QColor("#ff8080"))
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, "Longitudes inválidas")
            return

        try:
            A, B, C, D = self.solve_4bar(self.theta2)
        except ValueError:
            painter.setPen(QColor("#ff8080"))
            painter.drawText(
                self.rect(),
                Qt.AlignmentFlag.AlignCenter,
                "Configuración no ensamblable para este ángulo",
            )
            return
        
        # --- Estilos de dibujo ---
        pen_link = QPen(QColor("#00ffcc"), 6) # Cian brillante para eslabones
        pen_joint = QPen(QColor("#ff3366"), 8) # Rosa/rojo para juntas
        pen_text = QPen(QColor("#ffffff"))
        font = QFont("Arial", 10, QFont.Weight.Bold)
        painter.setFont(font)
        
        # --- Dibujar Eslabones ---
        painter.setPen(pen_link)
        painter.drawLine(A, B) # Eslabón 1 (Fijo)
        painter.drawLine(A, C) # Eslabón 2 (Manivela)
        painter.drawLine(C, D) # Eslabón 3 (Acoplador)
        painter.drawLine(B, D) # Eslabón 4 (Balancín)
        
        # --- Dibujar Juntas (Círculos) ---
        painter.setPen(pen_joint)
        painter.setBrush(QBrush(QColor("#ff3366")))
        for point in [A, B, C, D]:
            painter.drawEllipse(point, 6, 6)
            
        # --- Etiquetas de Eslabones y Juntas (CORREGIDO: casteo a int) ---
        painter.setPen(pen_text)
        painter.drawText(int(A.x() - 40), int(A.y() + 5), "A (Fijo)")
        painter.drawText(int(B.x() + 10), int(B.y() + 5), "B (Fijo)")
        painter.drawText(int(C.x() - 15), int(C.y() - 15), "C")
        painter.drawText(int(D.x() + 10), int(D.y() - 10), "D")
        
        painter.drawText(int(A.x() + self.L1/2 - 15), int(A.y() + 25), f"L1={self.L1}")
        painter.drawText(int(A.x() + self.L2/2 - 30), int(A.y() - self.L2/2), f"L2={self.L2}")
        painter.drawText(int(C.x() + (D.x()-C.x())/2 - 20), int(C.y() + (D.y()-C.y())/2 - 10), f"L3={self.L3}")
        painter.drawText(int(B.x() + (D.x()-B.x())/2 + 10), int(B.y() + (D.y()-B.y())/2), f"L4={self.L4}")

        # --- Panel de Información (Ley de Grashof) ---
        info_rect = QRect(400, 20, 180, 120)
        painter.setPen(QPen(QColor("#333333")))
        painter.setBrush(QBrush(QColor("#2a2a2a")))
        painter.drawRoundedRect(info_rect, 10, 10)
        
        lengths = sorted(self.linkage.lengths)
        shortest, p, q, longest = lengths
        grashof = shortest + longest <= p + q
        painter.setPen(QPen(QColor("#00ffcc")))
        painter.setFont(QFont("Arial", 9, QFont.Weight.Bold))
        painter.drawText(info_rect.x() + 10, info_rect.y() + 25, "LEY DE GRASHOF")
        painter.setPen(QPen(QColor("#ffffff")))
        painter.setFont(QFont("Arial", 8))
        painter.drawText(info_rect.x() + 10, info_rect.y() + 45, "S + L <= P + Q")
        painter.drawText(
            info_rect.x() + 10,
            info_rect.y() + 65,
            f"{shortest} + {longest} <= {p} + {q}",
        )
        painter.drawText(
            info_rect.x() + 10,
            info_rect.y() + 85,
            "CUMPLE" if grashof else "NO CUMPLE",
        )
        painter.drawText(
            info_rect.x() + 10,
            info_rect.y() + 105,
            f"Tipo: {self.linkage.calc_grashof()}",
        )


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simulador Mecanismo 4 Barras - José Carlos Ordoñez")
        self.resize(600, 500)
        
        central_widget = QWidget()
        layout = QVBoxLayout(central_widget)

        design_layout = QHBoxLayout()
        self.length_spins = {}
        for name, label, value in (
            ("L1", "L1 (Fijo)", 100),
            ("L2", "L2 (Manivela)", 40),
            ("L3", "L3 (Acoplador)", 120),
            ("L4", "L4 (Balancín)", 80),
        ):
            control_layout = QVBoxLayout()
            control_layout.addWidget(QLabel(label))
            spin_box = QSpinBox()
            spin_box.setRange(20, 300)
            spin_box.setSingleStep(5)
            spin_box.setValue(value)
            self.length_spins[name] = spin_box
            control_layout.addWidget(spin_box)
            design_layout.addLayout(control_layout)
        layout.addLayout(design_layout)

        self.design_label = QLabel()
        layout.addWidget(self.design_label)
        
        # Título
        title = QLabel("ANÁLISIS CINEMÁTICO: MECANISMO DE 4 BARRAS")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #00ffcc; font-size: 18px; font-weight: bold; margin: 10px;")
        layout.addWidget(title)
        
        # Simulador
        self.simulator = FourBarSimulator()
        layout.addWidget(self.simulator)

        save_button = QPushButton("Guardar Evidencia PNG")
        save_button.clicked.connect(self.guardar_evidencia)
        layout.addWidget(save_button)
        
        self.setCentralWidget(central_widget)
        for spin_box in self.length_spins.values():
            spin_box.valueChanged.connect(self.actualizar_diseno)
        self.actualizar_diseno()

    def actualizar_diseno(self):
        lengths = tuple(self.length_spins[name].value() for name in ("L1", "L2", "L3", "L4"))
        self.simulator.linkage = FourBarLinkage(*lengths)
        (
            self.simulator.L1,
            self.simulator.L2,
            self.simulator.L3,
            self.simulator.L4,
        ) = lengths

        ordered_lengths = sorted(lengths)
        shortest, p, q, longest = ordered_lengths
        grashof = shortest + longest <= p + q
        valid_geometry = longest < sum(ordered_lengths[:-1])
        grashof_text = "SÍ" if grashof else "NO"
        validation_text = "Mecanismo válido" if valid_geometry else "Longitudes inválidas"
        self.design_label.setText(
            f"Grashof: {grashof_text} ({self.simulator.linkage.calc_grashof()})\n"
            f"Grados de libertad (Kutzbach): {self.simulator.linkage.calc_kutzbach()}\n"
            f"Validación: {validation_text}"
        )

        self.simulator.design_valid = valid_geometry
        self.simulator.update()

    def guardar_evidencia(self):
        image = QImage(self.simulator.size(), QImage.Format.Format_ARGB32)
        image.fill(Qt.GlobalColor.transparent)
        painter = QPainter(image)
        self.simulator.render(painter)
        painter.end()

        filename = "evidencia_mecanismo.png"
        if image.save(filename, "PNG"):
            self.statusBar().showMessage(f"Evidencia guardada: {filename}", 5000)
        else:
            self.statusBar().showMessage(f"No se pudo guardar la evidencia: {filename}", 5000)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())