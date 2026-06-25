# Práctica 4 — Cruzar la calle

**Tipo de juego:** Llegar a una meta evitando enemigos

## Consigna: Refactorización de un juego a MVC

Se entrega un programa funcional desarrollado con Pygame, implementado en un único archivo `main.py`.

El objetivo de esta práctica es refactorizar el código aplicando el patrón Modelo-Vista-Controlador (MVC), según las convenciones del curso y los principios de programación orientada a objetos vistos en clase.

La funcionalidad original debe conservarse: el jugador debe subir hasta la meta evitando autos que se desplazan horizontalmente.

## Estructura esperada del proyecto

```text
/nombre-del-proyecto/
├── modelo/
│   ├── jugador.py
│   └── auto.py
├── vista/
│   ├── jugador_grafico.py
│   └── auto_grafico.py
├── controlador/
│   └── controlador.py
├── main.py
└── test/
    ├── test_jugador.py
    └── test_auto.py
```

Archivos principales esperados:

- `modelo/jugador.py`: clase Jugador.
- `modelo/auto.py`: clase Auto.
- `vista/jugador_grafico.py`: clase JugadorGrafico.
- `vista/auto_grafico.py`: clase AutoGrafico.
- `controlador/controlador.py`: clase Controlador.

## Aspectos técnicos a respetar

### 1. Modelo

Las clases del modelo deben representar únicamente lógica y estado: posición, tamaño, velocidad, puntaje, movimiento, reinicio o comportamiento propio del objeto.

Los modelos no deben importar `pygame` ni utilizar `pygame.Rect`.

### 2. Vista

Las clases de la vista deben encargarse de la representación gráfica.

La vista debe utilizar composición: cada objeto gráfico debe contener una instancia del modelo correspondiente.

La lógica de dibujo debe estar en la vista, no en el modelo.

### 3. Controlador

El archivo `controlador/controlador.py` debe encargarse de:

- manejar eventos de Pygame;
- leer el teclado;
- coordinar la interacción entre modelo y vista;
- controlar colisiones;
- controlar el flujo general del juego.

Debe conservarse la lógica de victoria al llegar arriba y derrota al colisionar con un auto.

### 4. main.py

El archivo `main.py` debe inicializar Pygame, crear la pantalla, instanciar los objetos principales y ejecutar el bucle del juego.

Debe poder ejecutarse correctamente con:

```bash
python main.py
```

### 5. Tests unitarios

Se deben incluir pruebas unitarias del modelo utilizando `unittest`.

Las pruebas deben poder ejecutarse con:

```bash
python -m unittest discover -s test
```

Las pruebas deben validar, como mínimo:

- creación correcta del jugador;
- detección de llegada a la meta;

## Rúbrica sugerida — total 10 puntos

| Criterio | Puntaje |
|---|---:|
| Separación correcta en Modelo, Vista y Controlador | 3 pts |
| Correcto uso de composición en la Vista | 1 pt |
| Funcionamiento sin errores desde `main.py` | 3 pts |
| Tests unitarios del modelo | 1 pt |
| Uso adecuado de convenciones del curso | 1 pt |
| Claridad del código y documentación | 1 pt |
| **Total** | **10 pts** |

## Entrega sugerida

Entregar el proyecto completo en un archivo `.zip` con el nombre:

`apellido_nombre_practica_N.zip`

Confirmar que `main.py` ejecuta el juego correctamente.

No debe contener el directorio `venv`.
