# Proyecto: Tratamiento de Imágenes

Este proyecto permite aplicar diversos filtros y transformaciones a imágenes utilizando Python y librerías científicas. Es un ejercicio práctico para el curso de Inteligencia Artificial.

## Requisitos

- Python 3.8 o superior
- Dependencias instalables con pip:
  - numpy
  - pillow
  - scipy

Instala las dependencias ejecutando:

```bash
pip install -r requirements.txt
```

## Estructura del Proyecto

- `main.py`: Script principal para ejecutar la aplicación de tratamiento de imágenes.
- `TratamientoImagenes.py`: Funciones para procesar y transformar imágenes.
- `imagenes/`: Carpeta donde debes colocar las imágenes a editar y donde se guardarán los resultados.
- `requirements.txt`: Lista de dependencias necesarias.

## Uso

La aplicación admite dos modos de ejecución: CLI e Interactivo.

### 1. Modo CLI

Sintaxis general:

```bash
python main.py <ruta_imagen> [filtros] [-o <ruta_salida>] [--show]
```

#### Opciones generales

| Flag | Descripción |
| :--- | :--- |
| `entrada` | Ruta de la imagen de entrada. |
| `-o`, `--output <ruta>` | Guarda la imagen procesada en la ruta indicada. |
| `--show` | Muestra el resultado en una ventana emergente. |
| `-h`, `--help` | Muestra la ayuda completa del comando. |

#### Filtros y transformaciones disponibles

| Flag | Parámetros | Descripción |
| :--- | :--- | :--- |
| `--brillo` | `VALOR` (`int`) | Ajusta el brillo (positivo aclara, negativo oscurece). |
| `--contraste` | `FACTOR` (`float`) | Ajusta el contraste lineal (ej. `1.5`). |
| `--contraste-mejorado` | `FACTOR` (`float >= 0`) | Aplica contraste no lineal / gamma. |
| `--croma` | `R G B` (`int int int`) | Elimina el color RGB indicado convirtiendo la imagen a RGBA transparente. |
| `--desplazar` | `DX DY` (`int int`) | Desplaza la imagen en píxeles sobre los ejes X e Y. |
| `--invertir` | *(ninguno)* | Invierte los colores de la imagen (negativo). |
| `--gris` | *(ninguno)* | Convierte a escala de grises ponderada (luminancia). |
| `--otro-gris` | *(ninguno)* | Convierte a escala de grises usando la media de canales RGB. |
| `--desenfoque` | `[KERNEL]` (`int`, opcional) | Aplica desenfoque promedio. Si no se indica tamaño, usa `5`. |
| `--rotar` | `{90, 180, 270}` | Rota la imagen en el ángulo indicado. |
| `--anular-canal` | `{r, g, b, 0, 1, 2}` | Pone a cero el canal indicado. **Se puede repetir** para anular varios canales. |
| `--bordes` | *(ninguno)* | Detecta bordes mediante operadores de Sobel. |

#### Ejemplos de uso en CLI

```bash
# Convertir a escala de grises y guardar el resultado
python main.py imagenes/foto.jpg --gris -o imagenes/foto_gris.png

# Encadenar varios filtros: subir brillo, desenfocar con kernel 7 y rotar 90°
python main.py imagenes/foto.jpg --brillo 30 --desenfoque 7 --rotar 90 -o imagenes/editada.png

# Anular los canales rojo y azul y ver el resultado en pantalla
python main.py imagenes/foto.jpg --anular-canal r --anular-canal b --show

# Aplicar croma eliminando verde (0, 255, 1) y guardar como PNG con transparencia
python main.py imagenes/croma.jpg --croma 0 255 1 -o imagenes/sin_fondo.png
```

> **Nota sobre el encadenamiento:** los filtros RGB (`--brillo`, `--contraste`, `--anular-canal`, `--invertir`, `--desenfoque`, `--desplazar`, `--rotar`) se aplican primero, seguidos de `--croma` (RGBA) y finalmente los filtros en 2D (`--gris`, `--otro-gris`, `--bordes`).

### 2. Modo Interactivo

Si prefieres trabajar paso a paso desde un menú en terminal, lanza la aplicación con `-i` o `--interactivo`:

```bash
python main.py -i
```

#### Flujo de trabajo

1. Al iniciar, introduce la ruta de la imagen que quieres editar (por ejemplo, `imagenes/foto.jpg`).
2. Selecciona una opción numérica del menú (`0` a `18`):
   - `0`: Salir y limpiar la terminal.
   - `1`: Cargar otra imagen.
   - `2`: Guardar la última imagen editada (indicando nombre y extensión, ej. `imagenes/salida.png`).
   - `3` – `18`: Aplicar cualquiera de los filtros disponibles (escala de grises, brillo, contraste, croma, desplazamiento, inversión, desenfoque, rotación, anulación de canales R/G/B, detección de bordes y contraste mejorado).
3. Cada filtro aplicado se previsualiza automáticamente en pantalla y queda guardado en memoria listo para exportar con la opción `2`.

## Funcionalidades Disponibles

- Ajustar brillo y contraste
- Aplicar croma (eliminar un color específico)
- Desplazar imagen
- Invertir colores
- Convertir a escala de grises
- Aplicar desenfoque (con kernel personalizado)
- Rotar imagen (90, 180, 270 grados)
- Anular canales de color (R, G, B)
- Detección de bordes (filtros de Sobel)

## Contribuciones

Si deseas contribuir:

1. Haz un fork del repositorio.
2. Crea una rama para tu funcionalidad (`git checkout -b feature/nueva-funcionalidad`).
3. Realiza un pull request.

## Licencia

Este proyecto está bajo la Licencia MIT.