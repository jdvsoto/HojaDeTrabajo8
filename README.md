# Hoja de Trabajo 8: Árboles y Sistemas Operativos

## Integrantes
- José Soto
- Santiago Maldonado

## Propósito

Este proyecto simula y compara el comportamiento de tres estructuras de árboles de búsqueda (BST, Splay Tree y Red-Black Tree) aplicadas a la gestión de procesos de un sistema operativo.

Cada proceso tiene un `pid` y un `vruntime` (tiempo de ejecución virtual), que es el mismo valor que usa el planificador CFS de Linux para decidir qué proceso corre a continuación. El objetivo es medir cuántas iteraciones (comparaciones) necesita cada árbol para insertar y buscar procesos bajo distintos escenarios de carga, y entender por qué Linux eligió el Red-Black Tree para su scheduler.

## Estructura del código

```
HojaDeTrabajo8/
├── process.py        # Clase Process (pid, vruntime)
├── nodes.py          # Clase Node (base para todos los árboles)
├── bst.py            # Árbol Binario de Búsqueda
├── splay_tree.py     # Splay Tree
├── docs/
│   └── uml.xml       # Diagrama UML importable en draw.io
└── README.md
```

## Cómo ejecutarlo

### Requisitos
```bash
pip install matplotlib
```

### Correr la simulación
```bash
python main.py
```

> **Nota:** El archivo `main.py` con los escenarios de benchmarking se agregará en una fase posterior del proyecto.
