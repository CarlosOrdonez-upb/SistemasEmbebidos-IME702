
# 🎡 Simulador Cinemático de Mecanismo Articulado

![Banner](sources/banner.jpg)


**Análisis y diseño de un mecanismo de cuatro barras (Manivela-Balancín)**

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![PyQt6](https://img.shields.io/badge/PyQt6-6.x-green?logo=qt&logoColor=white)](https://pypi.org/project/PyQt6/)


---

## 📖 Descripción del proyecto

Este repositorio contiene un **simulador interactivo** desarrollado en Python con PyQt6 para el análisis y visualización de un **mecanismo articulado de cuatro barras tipo Manivela-Balancín**.

El simulador permite:
- Visualizar la animación del mecanismo en tiempo real.
- Verificar la condición de Grashof y el tipo de mecanismo resultante.
- Calcular los grados de libertad mediante el criterio de Kutzbach.
- Experimentar con las dimensiones de los eslabones y observar el comportamiento.

> **Contexto académico:** Proyecto desarrollado para la asignatura de Sistemas Embebidos (IME702) de la Universidad Politécnica del Bicentenario, Ingeniería en Mecatrónica.

---

## 📋 Tabla de contenidos

1. [Requisitos](#-requisitos)
2. [Instalación](#-instalación)
3. [Uso](#-uso)
4. [Estructura del proyecto](#-estructura-del-proyecto)
5. [Fundamentos teóricos](#-fundamentos-teóricos)
6. [Diseño del mecanismo](#-diseño-del-mecanismo)
7. [Cálculos y resultados](#-cálculos-y-resultados)
8. [Autor](#-autor)
9. [Licencia](#-licencia)

---

## ⚙️ Requisitos

- Python 3.10 o superior.
- PyQt6 (interfaz gráfica).
- (Opcional) Entorno virtual para aislar dependencias.

```bash
# Instalar PyQt6
pip install PyQt6
```

---

## 🚀 Instalación

1. Clona este repositorio:
   ```bash
   git clone https://github.com/CarlosOrdonez-upb/SistemasEmbebidos-IME702/SimuladorCinematico

   ```

2. (Recomendado) Crea y activa un entorno virtual:
   ```bash
   python -m venv venv
   # En Windows:
   venv\Scripts\activate
   # En Linux/macOS:
   source venv/bin/activate
   ```

3. Instala las dependencias:
   ```bash
   pip install PyQt6
   ```

4. Ejecuta el simulador:
   ```bash
   python simulador.py
   ```

---

## 🎮 Uso

Al iniciar la aplicación, se abrirá una ventana con el simulador del mecanismo de cuatro barras.

- **Animación:** La manivela (eslabón de entrada) gira automáticamente a 360°.

![Simulacion](sources/manivela1.gif)

- **Controles:** Permiten modificar las longitudes de los eslabones, iniciar/pausar la animación o cambiar la velocidad.

![Simulacion](sources/manivela2.gif)

- **Panel de información:** Muestra los valores actuales de las longitudes, el cumplimiento de la condición de Grashof y los grados de libertad calculados.

---
## Nota de version anterior
> El archivo main.py del simulador no incluye animacion animada, el movimiento de angulo es manual, podra usarse para saber exactamente en que angulo se encuentra
![Simulacion](sources/main.png)

---

## 📂 Estructura del proyecto

```text
SimuladorCinematico/
├── main.py                 # Punto de entrada de la aplicación
├── simulador.py            # Lógica del mecanismo y animación
├── sources/                # Recursos gráficos e imágenes
│   ├── banner.jpg
│   └── simulador.gif
├── README.md               # Este archivo
└── requirements.txt        # Dependencias (si existe)
```

*(Ajusta esta estructura según los archivos reales de tu repositorio).*

---

## 📚 Fundamentos teóricos

### 1. Conceptos básicos de mecanismos

- **Mecanismo:** Conjunto de cuerpos rígidos conectados mediante juntas que transmiten o transforman movimiento y fuerza. Ejemplos: biela-manivela, tijeras, limpiaparabrisas.
- **Máquina:** Dispositivo que utiliza energía para realizar un trabajo útil, compuesto por uno o varios mecanismos. Ejemplos: motor de combustión, torno CNC, robot industrial.
- **Eslabón:** Cuerpo rígido con al menos dos nodos. Se clasifican en binarios (2 nodos), ternarios (3 nodos) y cuaternarios (4 nodos). Por función: fijo (bastidor), entrada (manivela), salida (balancín) y acoplador.
- **Junta (par cinemático):** Conexión física que permite cierto movimiento relativo. Ejemplos: articulación revoluta (perno), corredera (pistón), junta esférica.
- **Cadena cinemática:** Conjunto de eslabones unidos por juntas. Puede ser cerrada (bicicleta) o abierta (brazo robótico).
- **Par inferior vs. par superior:** Los pares inferiores tienen contacto superficial (revoluta, prismática); los superiores, contacto puntual o lineal (levas, engranajes).
- **Mecanismo articulado:** Usa exclusivamente pares inferiores. **No articulado:** incluye pares superiores (ej. piñón-cremallera).

### 2. Uniones y grados de libertad

- **Características geométricas:** Forma y dimensiones del acoplamiento (diámetro de perno, longitud de guía).
- **Características cinemáticas:** Movimientos permitidos y restricciones. Una junta revoluta permite 1 rotación y restringe 2 traslaciones.
- **Características cinéticas:** Transmisión de fuerzas y pares, fricción y desgaste (fricción seca o lubricación hidrodinámica).
- **Grados de libertad (GL):** Número de parámetros independientes para definir la posición del mecanismo. Determinan cuántos actuadores se necesitan.

**Criterio de Kutzbach (mecanismos planos):**

$$
GL = 3(L - 1) - 2J_1 - J_2
$$

Donde:
- $L$ = número de eslabones.
- $J_1$ = juntas de 1 grado de libertad (revolutas, prismáticas).
- $J_2$ = juntas de 2 grados de libertad.

**Ejemplo:** Para un mecanismo de 4 barras con 4 juntas revolutas:


$$
GL = 3(4 - 1) - 2(4) - 0 = 9 - 8 = 1 \text{ GL}
$$


---

## 🔧 Diseño del mecanismo

Se diseñó un mecanismo de **cuatro barras tipo Manivela-Balancín**.

![Simulador](sources/simulador.gif)

**Funcionamiento:** La manivela (eslabón de entrada) gira 360° y transmite movimiento oscilante al balancín (eslabón de salida) a través del acoplador.

**Dimensiones seleccionadas:**

| Eslabón | Función | Longitud (mm) |
| :--- | :--- | :--- |
| L₁ | Fijo / Bastidor | 100 |
| L₂ | Manivela / Entrada | 40 |
| L₃ | Acoplador | 120 |
| L₄ | Balancín / Salida | 80 |

### Inversión cinemática

Fijar distintos eslabones de la misma cadena genera mecanismos diferentes (bomba de mano, motor de combustión, etc.) sin cambiar las longitudes relativas.

### Ley de Grashof

**Enunciado:** En un mecanismo de 4 barras, al menos un eslabón puede dar una vuelta completa si:


$$

s + l \le p + q\

$$


Donde s es el eslabón más corto, l el más largo, y p y q los otros dos.

**Aplicación a nuestro diseño:**

- `s = 40` (L₂), `l = 120` (L₃), `p = 100` (L₁), `q = 80` (L₄)
- `40 + 120 ≤ 100 + 80` → `160 ≤ 180` ✅ **Se cumple Grashof.**
- Como el eslabón más corto (L₂) es adyacente al fijo (L₁), el mecanismo es **Manivela-Balancín**.

---

## 🧮 Cálculos y resultados

**Grados de libertad (Kutzbach):**

```text
L = 4 (eslabones)
J₁ = 4 (juntas revolutas)
J₂ = 0

GL = 3(4 - 1) - 2(4) - 0 = 9 - 8 = 1 GL
```

**Conclusión:** El mecanismo requiere un solo actuador (la manivela) para moverse de forma controlada.

---

## 👤 Autor

**Jose Carlos Ordoñez Bravo**
- Matrícula: 24033002
- Ingeniería en Mecatrónica
- Universidad Politécnica del Bicentenario
- Profesor: Jorge Martinez Rivera
- Silao, Guanajuato, México. Noviembre 2026.

---

 ## 📄Autor y licencia

© 2026 Jose Carlos Ordoñez Bravo, Proyecto: Sistemas Embebidos 

**Todos los derechos reservados.**

Este repositorio y su contenido (código fuente, diagramas, documentación y simulaciones) han sido desarrollados exclusivamente con fines académicos y evaluativos el proyecto **IME702 - Sistemas Embebidos**.

Queda estrictamente prohibida su reproducción, distribución, modificación o uso comercial sin la autorización expresa y por escrito de los autores. El acceso a este repositorio no otorga ninguna licencia sobre las obras contenidas en él.

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Si deseas mejorar el simulador o la documentación, abre un *issue* o envía un *pull request*.
