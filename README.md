# Interactive Dynamic Convex Hull Visualizer

Este proyecto consiste en un prototipo gráfico e interactivo desarrollado en Python y Pygame diseñado para la simulación y el estudio visual de algoritmos de **Cáscara Convexa Dinámica (Dynamic Convex Hull)**. 

La herramienta permite experimentar y comprender en tiempo real la diferencia de rendimiento entre algoritmos incrementales online de inserción y la reconstrucción estática tradicional cuando ocurren colapsos en el contorno geométrico.

## Características Principales

*   **Inserción Dinámica en Tiempo Incremental ($O(h)$)**: Al insertar un nuevo punto, el sistema calcula de manera eficiente su visibilidad (las tangentes extremas) con respecto a la cáscara actual en tiempo $O(h)$ (donde $h$ es el número de vértices de la cáscara). En lugar de vaciar y reordenar todo el conjunto de puntos en $O(n \log n)$, simplemente reemplaza las aristas visibles, logrando actualizaciones fluidas de menos de `0.1 ms`.
*   **Detección de Colapso Geométrico**: Si un punto eliminado sitting dentro del contorno es borrado por el usuario, el sistema no realiza ninguna operación matemática en el borde (costo $O(1)$). En caso de eliminar un vértice estructural del contorno, la cáscara colapsa y se reconstruye utilizando la técnica estática de Monotone Chain (Andrew's Algorithm).
*   **HUD de Telemetría y Profiling**: Una interfaz minimalista en la esquina superior izquierda rastrea y muestra:
    *   La cantidad total de puntos simulados.
    *   El número de vértices activos que componen el contorno.
    *   La velocidad exacta (en milisegundos de precisión) que tomó la última inserción o eliminación, coloreándose en rojo cuando se activa una reconstrucción por colapso para evidenciar la diferencia de complejidad.
*   **Estética Premium**: Diseño visual sobre modo oscuro con puntos flotantes y trazado poligonal en un vibrante verde neón.

## Estructura del Repositorio

```text
dynamic_convex_hull/
├── README.md
├── requirements.txt
├── geometry_math.py
├── dynamic_hull.py
└── visualizer.py
```

## Guía de Instalación y Ejecución

1. Descarga e instala los módulos necesarios:
   ```bash
   pip install -r requirements.txt
   ```
2. Lanza el visualizador interactivo:
   ```bash
   python visualizer.py
   ```

## Controles Interactivos

*   **Click Izquierdo (Botón 1)**: Coloca un punto blanco de coordenadas `(x, y)` en el lienzo.
*   **Click Derecho (Botón 3)**: Elimina el punto más cercano si el cursor está dentro de un radio de `15 píxeles`.
