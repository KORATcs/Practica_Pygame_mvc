# Práctica 2 — Esquivar bloques

**Tipo de juego:** Esquivar obstáculos

## Consigna: Refactorización de un juego a MVC

Se entrega un programa funcional desarrollado con Pygame, implementado en un único archivo `main.py`.

El objetivo de esta práctica es refactorizar el código aplicando el patrón Modelo-Vista-Controlador (MVC), según las convenciones del curso y los principios de programación orientada a objetos vistos en clase.

La funcionalidad original debe conservarse: el jugador debe moverse horizontalmente en la parte inferior de la pantalla y evitar bloques que caen desde arriba.

## Estructura esperada del proyecto

```text
/nombre-del-proyecto/
├── modelo/
│   ├── personaje.py
│   └── obstaculo.py
├── vista/
│   ├── personaje_grafico.py
│   └── obstaculo_grafico.py
├── controlador/
│   └── controlador.py
├── main.py
└── test/
    ├── test_personaje.py
    └── test_obstaculo.py
```

Archivos principales esperados:

- `modelo/personaje.py`: clase Personaje.
- `modelo/obstaculo.py`: clase Obstaculo.
- `vista/personaje_grafico.py`: clase PersonajeGrafico.
- `vista/obstaculo_grafico.py`: clase ObstaculoGrafico.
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

En esta práctica sí se espera separar también el obstáculo, porque tiene estado y comportamiento propio.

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

- creación correcta del personaje;
- movimiento horizontal del personaje;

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
