"""Cálculos de posición para un mecanismo plano de cuatro barras."""

import math


class FourBarLinkage:
    """Modelo geométrico de un mecanismo de cuatro barras."""

    def __init__(self, L1: float, L2: float, L3: float, L4: float) -> None:
        self.L1 = float(L1)
        self.L2 = float(L2)
        self.L3 = float(L3)
        self.L4 = float(L4)
        if any(not math.isfinite(length) or length <= 0 for length in self.lengths):
            raise ValueError("Todas las longitudes deben ser números positivos y finitos.")

    @property
    def lengths(self) -> tuple[float, float, float, float]:
        return self.L1, self.L2, self.L3, self.L4

    def calc_grashof(self) -> str:
        """Clasifica el mecanismo según Grashof y el eslabón fijo L1."""
        shortest = min(self.lengths)
        longest = max(self.lengths)
        middle = sorted(self.lengths)[1:3]
        grashof_limit = sum(middle)

        if shortest + longest > grashof_limit:
            return "doble balancín"

        if self.L1 == shortest:
            mechanism_type = "doble manivela"
        elif self.L2 == shortest or self.L4 == shortest:
            mechanism_type = "manivela-balancín"
        else:
            mechanism_type = "doble balancín"

        if math.isclose(shortest + longest, grashof_limit, rel_tol=1e-12, abs_tol=1e-12):
            return f"{mechanism_type} (caso límite de Grashof)"
        return mechanism_type

    def calc_kutzbach(self) -> int:
        """Retorna la movilidad planar para cuatro eslabones y cuatro pares R."""
        links = 4
        revolute_pairs = 4
        higher_pairs = 0
        return 3 * (links - 1) - 2 * revolute_pairs - higher_pairs

    def solve_kinematics(
        self, theta2_deg: float
    ) -> tuple[
        float,
        float,
        tuple[tuple[float, float], tuple[float, float], tuple[float, float], tuple[float, float]],
    ]:
        """Retorna theta3, theta4 (grados) y las coordenadas A, B, C, D.

        Los ángulos son antihorarios desde el eje x positivo. Se selecciona
        la intersección de círculos con D en el lado positivo de C hacia B.
        """
        if not math.isfinite(theta2_deg):
            raise ValueError("El ángulo de entrada debe ser finito.")

        theta2 = math.radians(theta2_deg)
        A = (0.0, 0.0)
        B = (self.L1, 0.0)
        C = (self.L2 * math.cos(theta2), self.L2 * math.sin(theta2))

        dx = B[0] - C[0]
        dy = B[1] - C[1]
        distance = math.hypot(dx, dy)
        if distance == 0:
            raise ValueError("La configuración no determina una posición única para la junta D.")

        tolerance = 1e-12 * max(self.L3, self.L4, distance, 1.0)
        if distance > self.L3 + self.L4 + tolerance or distance < abs(self.L3 - self.L4) - tolerance:
            raise ValueError("No existe una configuración ensamblable para este ángulo.")

        along = (self.L3**2 - self.L4**2 + distance**2) / (2 * distance)
        height_squared = self.L3**2 - along**2
        squared_tolerance = 1e-12 * max(self.L3**2, along**2, 1.0)
        if height_squared < -squared_tolerance:
            raise ValueError("No existe una configuración ensamblable para este ángulo.")
        height = math.sqrt(max(0.0, height_squared))

        unit_x = dx / distance
        unit_y = dy / distance
        D = (
            C[0] + along * unit_x - height * unit_y,
            C[1] + along * unit_y + height * unit_x,
        )

        theta3 = math.degrees(math.atan2(D[1] - C[1], D[0] - C[0]))
        theta4 = math.degrees(math.atan2(D[1] - B[1], D[0] - B[0]))
        return theta3, theta4, (A, B, C, D)