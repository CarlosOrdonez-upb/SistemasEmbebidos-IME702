# Formato IME — Reporte de proyecto

## Portada

**Universidad:** [Nombre de la universidad]  
**Programa:** [Nombre del programa]  
**Asignatura:** [Nombre de la asignatura]  
**Título del proyecto:** Simulador cinemático de un mecanismo de cuatro barras  
**Nombre:** [Nombre completo]  
**Matrícula:** [Número de matrícula]  
**Docente:** [Nombre del docente]  
**Fecha:** [DD/MM/AAAA]

---

## Parte 1. Fundamentos

Complete cada definición y agregue un ejemplo relacionado con el mecanismo analizado.

| Concepto | Definición | Ejemplo |
|---|---|---|
| Mecanismo | [Definición] | [Ejemplo] |
| Máquina | [Definición] | [Ejemplo] |
| Eslabón | [Definición] | [Ejemplo] |
| Junta | [Definición] | [Ejemplo] |
| Cadena cinemática | [Definición] | [Ejemplo] |
| Par cinemático | [Definición] | [Ejemplo] |

## Parte 2. Uniones y GL

### Características geométricas

| Unión/par | Tipo | Superficies o elementos en contacto | Restricción geométrica |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |

### Características cinemáticas

| Unión/par | Movimiento relativo permitido | Grados de libertad del par | Observaciones |
|---|---|---:|---|
| | | | |
| | | | |
| | | | |
| | | | |

### Características cinéticas

| Unión/par | Fuerzas o momentos transmitidos | Reacciones consideradas | Observaciones |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |

### Fórmula de Kutzbach

Para un mecanismo plano:

\[
M = 3(n - 1) - 2J_1 - J_2
\]

Donde \(M\) es la movilidad, \(n\) es el número de eslabones (incluido el fijo), \(J_1\) es el número de pares inferiores y \(J_2\) es el número de pares superiores.

| Variable | Descripción | Valor del mecanismo |
|---|---|---:|
| \(n\) | Número de eslabones, incluido el fijo | [ ] |
| \(J_1\) | Número de pares inferiores | [ ] |
| \(J_2\) | Número de pares superiores | [ ] |
| \(M\) | Grados de libertad calculados | [ ] |

**Sustitución y cálculo:**  
[Desarrollar el cálculo de movilidad.]

## Parte 3. Diseño del mecanismo

### Dibujo con dimensiones

![Dibujo del mecanismo de cuatro barras con dimensiones](ruta/al/dibujo_con_dimensiones.png)

**Descripción del dibujo y unidades:**  
[Indicar dimensiones, escala, juntas y eslabón fijo.]

### Inversión cinemática

[Explicar qué es una inversión cinemática e identificar las inversiones posibles de la cadena de cuatro barras. Indicar cuál se analiza en este proyecto y justificar la selección del eslabón fijo.]

### Aplicación de la Ley de Grashof

Registrar las longitudes usadas en el simulador:

| Eslabón | Descripción | Longitud |
|---|---|---:|
| \(L_1\) | Fijo (bastidor) | [ ] |
| \(L_2\) | Manivela (entrada) | [ ] |
| \(L_3\) | Acoplador | [ ] |
| \(L_4\) | Balancín (salida) | [ ] |

Sea \(s\) el eslabón más corto, \(l\) el más largo y \(p,q\) los otros dos:

\[
s + l = [\,] + [\,] = [\,], \qquad p + q = [\,] + [\,] = [\,]
\]

**Evaluación:** \([s+l]\) [\(\le\) / \(>\)] \([p+q]\)  
**¿Cumple la condición de Grashof?:** [Sí/No]  
**Tipo de mecanismo según el simulador:** [Doble manivela / Manivela-balancín / Doble balancín]  
**Interpretación:** [Explicar qué eslabones pueden girar completamente y por qué.]

### Cálculo de grados de libertad

[Aplicar la fórmula de Kutzbach al mecanismo; identificar los eslabones, los pares revolutos y el resultado.]

## Parte 4. Resultados y conclusiones

### Resultados

[Presentar posiciones angulares, configuraciones observadas, dimensiones utilizadas y evidencia obtenida del simulador.]

**Evidencia fotográfica del mecanismo:**  
![Mecanismo simulado](mecanismo_evidencia.png)

### Conclusiones

1. [Conclusión sobre la clasificación de Grashof.]
2. [Conclusión sobre la movilidad y el movimiento del mecanismo.]
3. [Conclusión sobre el modelo, sus limitaciones o posibles mejoras.]

## Bibliografía

- Norton, R. L. *Diseño de maquinaria: síntesis y análisis de máquinas y mecanismos*. [Edición, editorial y año].
- Hibbeler, R. C. *Ingeniería mecánica: dinámica*. [Edición, editorial y año].
- Erdman, A. G., Sandor, G. N. y Kota, S. *Diseño de mecanismos: análisis y síntesis*. [Edición, editorial y año].
