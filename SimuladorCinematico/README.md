![Banner](sources/banner.jpg)


# ANÁLISIS Y DISEÑO DE MECANISMO ARTICULADO

**Universidad Politécnica del Bicentenario**  
**Ingeniería en Mecatrónica**  
**Nombre del alumno:** Jose Carlos Ordoñez Bravo 
**Matrícula:** 24033002  
**Profesor:** Jorge Martinez Rivera
**Silao, Gto. a 30 de noviembre de 2026.**

---

## PARTE 1. FUNDAMENTOS Y ELEMENTOS DE MECANISMOS

**1.1 Concepto de mecanismo**  
*Definición:* Conjunto de cuerpos rígidos conectados mediante juntas que tienen como propósito transmitir o transformar movimiento y fuerza.  
*Ejemplos:* Mecanismo de biela-manivela en un motor, tijeras, limpiaparabrisas.


**1.2 Concepto de máquina**  
*Definición:* Dispositivo que utiliza energía para realizar un trabajo útil, compuesto por uno o varios mecanismos que transforman fuerzas y movimientos.  
*Ejemplos:* Motor de combustión interna, torno CNC, robot industrial.

**1.3 Concepto de eslabón y clasificación**  
*Definición:* Cuerpo rígido que posee al menos dos nodos (puntos de unión con otros eslabones).  
*Clasificación:* 
- Binario (2 nodos), Ternario (3 nodos), Cuaternario (4 nodos).
- Eslabón fijo (bastidor), eslabón de entrada (manivela), eslabón de salida (balancín) y acoplador.

**1.4 Concepto de junta**  
*Definición:* Conexión física entre dos o más eslabones que permite cierto grado de movimiento relativo entre ellos.  
*Ejemplos:* Articulación revoluta (perno), corredera (pistón), junta esférica.

**1.5 Concepto de cadena cinemática**  
*Definición:* Conjunto de eslabones conectados por juntas formando una cadena cerrada o abierta.  
*Ejemplos:* Cadena de una bicicleta (cerrada), brazo robótico antropomórfico (abierta).

**1.6 Concepto de par cinemático**  
*Definición:* Sinónimo de junta; clasificación de la conexión según el tipo de contacto y movimiento permitido.  
*Clasificación:* Pares inferiores (contacto superficial, ej. revoluta, prismática) y pares superiores (contacto puntual o lineal, ej. levas, engranajes).

**1.7 Concepto de mecanismo articulado y no articulado**  
*Definición:* Los articulados usan exclusivamente pares inferiores (revolutos o prismáticos), mientras que los no articulados incluyen pares superiores (como mecanismos de levas o engranajes).  
*Ejemplos:* Articulado: Mecanismo de 4 barras. No articulado: Sistema piñón-cremallera.

---

## PARTE 2. CARACTERÍSTICAS DE LAS UNIONES Y GRADOS DE LIBERTAD

**2.1 Características geométricas de las uniones**  
*Definición:* Describen la forma y dimensiones físicas que permiten el acoplamiento.  
*Ejemplos:* Diámetro del perno en una junta revoluta, longitud de la guía en una junta prismática.

**2.2 Características cinemáticas de las uniones**  
*Definición:* Describen los movimientos relativos permitidos (traslación, rotación) y las restricciones impuestas.  
*Características:* Una junta revoluta permite 1 rotación y restringe 2 traslaciones.

**2.3 Características cinéticas de las uniones**  
*Definición:* Relacionadas con la transmisión de fuerzas y pares a través de la unión, incluyendo fricción y desgaste.  
*Clasificación:* Uniones con fricción seca (Coulomb) o con lubricación hidrodinámica.

**2.4 Concepto grados de libertad (GL) y su importancia**  
*Definición:* Número de parámetros independientes necesarios para definir completamente la posición de un mecanismo.  
*Fórmula (Kutzbach):* GL = 3(L - 1) - 2J₁ - J₂  
*Importancia:* Determina cuántos actuadores (motores) se necesitan para controlar el mecanismo de forma determinista.

**2.5 Criterio de Kutzbach y su importancia**  
*Definición:* Fórmula general para calcular los grados de libertad de un mecanismo plano.  
*Ejemplo de aplicación:* Para 4 eslabones (L=4) y 4 juntas revolutas (J₁=4, J₂=0): GL = 3(4-1) - 2(4) = 9 - 8 = 1 GL.

---

## PARTE 3. DISEÑO DE MECANISMO ARTICULADO

**3.1 Diseño geométrico de un mecanismo articulado**  
Se diseñó un mecanismo de **cuatro barras tipo Manivela-Balancín**.  
![Simulador](sources/simulador.gif)


*Funcionamiento:* La manivela (eslabón de entrada) gira 360°, transmitiendo movimiento oscilante al balancín (eslabón de salida) a través del acoplador.  
*Dimensiones seleccionadas:*
- Eslabón 1 (Fijo / Bastidor): L₁ = 100 mm
- Eslabón 2 (Manivela / Entrada): L₂ = 40 mm
- Eslabón 3 (Acoplador): L₃ = 120 mm
- Eslabón 4 (Balancín / Salida): L₄ = 80 mm

**3.2 Inversión cinemática**  
*Concepto:* Obtención de diferentes mecanismos fijando distintos eslabones de la misma cadena cinemática, sin cambiar las longitudes relativas.  
*Importancia:* Permite generar múltiples funcionalidades (ej. bomba de mano, motor de combustión) a partir del mismo conjunto de piezas.

**3.3 Ley de Grashof: interpretación y aplicación**  
*Concepto:* En un mecanismo de 4 barras, al menos un eslabón podrá dar una vuelta completa si la suma del eslabón más corto (s) y el más largo (l) es menor o igual a la suma de los otros dos (p + q).  
*Fórmula:* s + l ≤ p + q  
*Aplicación al diseño:* 
- s = 40 (L₂), l = 120 (L₃), p = 100 (L₁), q = 80 (L₄)
- 40 + 120 ≤ 100 + 80  →  160 ≤ 180. **Se cumple la condición de Grashof.**
- Como el eslabón más corto (L₂) es adyacente al fijo (L₁), el mecanismo es **Manivela-Balancín**.

**3.4 Determinación de los grados de libertad**  
Usando el criterio de Kutzbach para mecanismos planos:
- L (eslabones) = 4
- J₁ (juntas con 1 GL, revolutas) = 4
- J₂ (juntas con 2 GL) = 0
- GL = 3(4 - 1) - 2(4) - 0 = 9 - 8 = **1 Grado de Libertad**.  
*Conclusión:* El mecanismo requiere un solo actuador (la manivela) para moverse de forma controlada.

**3.5 Construcción del mecanismo articulado**  
*(Nota para el alumno: Aquí pega una captura de pantalla de tu simulador en PyQt6 mostrando el mecanismo y las dimensiones).*


**