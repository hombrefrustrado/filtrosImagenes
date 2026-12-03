import argparse
import sys
import os
import TratamientoImagenes as ti
import numpy as np
from PIL import Image

def cargarImagen(path:str) -> np.array:
    if not os.path.isfile(path):
        raise FileNotFoundError("No se encontro ese archivo en esa ruta.")
    
    imagen = Image.open(path)
    imagen_array = np.array(imagen)
    imagen_array=imagen_array[:,:,:3]
    return imagen_array

def ponerArchivo():
    path = input("Indica la ruta de la imagen: ")
    if not os.path.isfile(path):
        raise FileNotFoundError("Archivo no encontrado")
    return cargarImagen(path)

def guardarImagen(imagen:str,ruta_guardar:str) -> None:
    if imagen is None:
        raise ValueError("No hay ninguna imagen para guardar")
    if len(ruta_guardar.split('/')) != 1 and not os.path.exists('/'.join(ruta_guardar.split('/')[:-1])):
        raise ValueError("Path inexistente")
    if imagen.ndim == 2:
        Image.fromarray(imagen, 'L').save(ruta_guardar)
    else:
        Image.fromarray(imagen).save(ruta_guardar)
    print(f"Imagen guardada en {ruta_guardar}")
    
def mostrar_imagen(img) -> None:
    Image.fromarray(img).show()

def limpiar_terminal():
  """Limpia la terminal.  Usa 'clear' en Linux/macOS y 'cls' en Windows."""
  if os.name == "posix":  # Linux/macOS
    os.system("clear")
  elif os.name == "nt":  # Windows
    os.system("cls")

def modo_interactivo() -> None:
    print("Para usar la aplicación debes de meter un archivo en la carpeta imagenes y decir el nombre a continuación \n")
    imagen = ponerArchivo()
    print("Bienvenido al programa para tratamiento de imagenes")
    imagen_editada = None
    while(True):

        boton = int(
            input(
                "Pulsa uno de los siguientes botones para seleccionar una opción\n"
                "0 - Salir\n"
                "1 - Cambiar la imagen a editar\n"
                "2 - Guardar imagen\n"
                "3 - Aplicar filtro de gris\n"
                "4 - Ajustar brillo\n"
                "5 - Ajustar contraste\n"
                "6 - Aplicar croma\n"
                "7 - Desplazar imagen\n"
                "8 - Invertir colores\n"
                "9 - Convertir a gris\n"
                "10 - Aplicar desenfoque\n"
                "11 - Rotar imagen\n"
                "12 - Anular canal R\n"
                "13 - Anular canal G\n"
                "14 - Anular canal B\n"
                "15 - Detectar bordes\n"
                "16 - eliminar el color que quieras\n"
                "17 - desenfoque con kernel personalizado\n"
                "18 - Aplicar contraste mejorado\n"
                "Boton: "
            )
        )
        print("\n")
        match boton:
            case 0:
                break
            case 1:
                imagen = ponerArchivo()
            case 2:
                nombre_guardar = input("Introduce el nombre y ruta para guardar la imagen (incluye la extensión, por ejemplo: salida.png): ")
                guardarImagen(imagen_editada, nombre_guardar)
            case 3:
                imagen_editada = ti.convertir_a_gris(imagen)
                Image.fromarray(imagen_editada, 'L').show(title="Escala de Grises")
            case 4:
                valor = int(input("Introduce el valor de brillo a ajustar (ejemplo: 50): "))
                imagen_editada = ti.ajustar_brillo(imagen, valor)
                Image.fromarray(imagen_editada).show(title="Brillo Ajustado")
            case 5:
                valor = float(input("Introduce el factor de contraste (ejemplo: 1.5): "))
                imagen_editada = ti.ajustar_contraste(imagen, valor)
                Image.fromarray(imagen_editada).show(title="Contraste Ajustado")
                
            case 6:
                croma_img = np.array(Image.open(os.path.join(os.getcwd(), "imagenes", "croma.jpg")))
                imagen_editada = ti.aplicar_croma(croma_img, [0, 255, 1])
                Image.fromarray(imagen_editada, 'RGBA').show(title="Croma Aplicado")
            case 7:

                dx = int(input("Introduce el desplazamiento en X (ejemplo: 50): "))
                dy = int(input("Introduce el desplazamiento en Y (ejemplo: 30): "))
                imagen_editada = ti.desplazar_imagen(imagen, dx, dy)
                Image.fromarray(imagen_editada).show(title="Imagen Desplazada")
            case 8:
                imagen_editada = ti.invertir_colores(imagen)
                Image.fromarray(imagen_editada).show(title="Colores Invertidos")
            case 9:
                imagen_editada = ti.convertir_a_gris(imagen)
                Image.fromarray(imagen_editada, 'L').show(title="Escala de Grises")
            case 10:
                imagen_editada = ti.aplicar_desenfoque(imagen)
                Image.fromarray(imagen_editada).show(title="Imagen Desenfocada")
            case 11:
                angulo = int(input("Introduce el ángulo de rotación (ejemplo: 90): "))
                imagen_editada = ti.rotar_imagen(imagen, angulo=angulo)
                Image.fromarray(imagen_editada).show(title="Imagen Rotada")
            case 12:
                imagen_editada = ti.anular_canal(imagen, 0)
                Image.fromarray(imagen_editada).show(title="Imagen sin canal R")
            case 13:
                imagen_editada = ti.anular_canal(imagen, 1)
                Image.fromarray(imagen_editada).show(title="Imagen sin canal G")
            case 14:
                imagen_editada = ti.anular_canal(imagen, 2)
                Image.fromarray(imagen_editada).show(title="Imagen sin canal B")
            case 15:
                imagen_editada = ti.detectar_bordes(imagen)
                Image.fromarray(imagen_editada).show(title="Imagen (bordes)")
            case 16:
                r = int(input("Introduce el valor R del color a eliminar (ejemplo: 0): "))
                g = int(input("Introduce el valor G del color a eliminar (ejemplo: 255): "))
                b = int(input("Introduce el valor B del color a eliminar (ejemplo: 1): "))
                imagen_editada = ti.aplicar_croma(imagen, [r, g, b])
                Image.fromarray(imagen_editada, 'RGBA').show(title="Croma Aplicado")
            case 17:
                kernel = int(input("Introduzca el tamaño del kernel del desenfoque: "))
                imagen_editada=ti.aplicar_desenfoque(imagen,tamano_kernel=kernel)
                Image.fromarray(imagen_editada).show(title="Kernel.jpg")
            case 18:
                constraste:float = float(input("Introduzca el contraste deseado un número mayor que 0: "))
                if(constraste<0):
                    print("Ese valor no es valido")
                    continue
                imagen_editada = ti.contraste(imagen, constraste)
                Image.fromarray(imagen_editada).show(title="Contrastada lol.jpg")
            case _:
                print("boton no definido, pruebe de nuevo\n")
    limpiar_terminal()

def ejecutar_cli(args: argparse.Namespace) -> None:
    img = cargarImagen(args.entrada)

    if args.brillo is not None:
        img = ti.ajustar_brillo(img, args.brillo)
    if args.contraste is not None:
        img = ti.ajustar_contraste(img, args.contraste)
    if args.contraste_mejorado is not None:
        if args.contraste_mejorado < 0:
            raise ValueError("El factor de contraste mejorado debe ser mayor o igual que 0.")
        img = ti.contraste(img, args.contraste_mejorado)
    if args.anular_canal:
        mapa_canales = {"r": 0, "g": 1, "b": 2, "0": 0, "1": 1, "2": 2}
        for canal in args.anular_canal:
            img = ti.anular_canal(img, mapa_canales[canal.lower()])
    if args.invertir:
        img = ti.invertir_colores(img)
    if args.desenfoque is not None:
        img = ti.aplicar_desenfoque(img, tamano_kernel=args.desenfoque)
    if args.desplazar is not None:
        dx, dy = args.desplazar
        img = ti.desplazar_imagen(img, dx, dy)
    if args.rotar is not None:
        img = ti.rotar_imagen(img, angulo=args.rotar)
    if args.croma is not None:
        img = ti.aplicar_croma(img, args.croma)
    if args.gris:
        img = ti.convertir_a_gris(img)
    if args.otro_gris:
        img = ti.otro_gris(img)
    if args.bordes:
        img = ti.detectar_bordes(img)

    if args.show:
        mostrar_imagen(img)
    if args.output:
        guardarImagen(img, args.output)


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Herramienta de procesamiento de imagenes (CLI y modo interactivo)"
    )
    parser.add_argument("entrada", nargs="?", help="Ruta de la imagen de entrada")
    parser.add_argument("-i", "--interactivo", action="store_true", help="Fuerza el modo interactivo clasico")
    parser.add_argument("-o", "--output", help="Ruta para guardar la imagen resultante.")
    parser.add_argument("--show", action="store_true", help="Muestra el resultado en pantalla.")

    filtros = parser.add_argument_group("Filtros y transformaciones")
    filtros.add_argument("--brillo", type=int, metavar="VALOR", help="Ajusta el brillo (positivo o negativo).")
    filtros.add_argument("--contraste", type=float, metavar="FACTOR", help="Ajusta el contraste lineal (ej: 1.5).")
    filtros.add_argument(
        "--contraste-mejorado",
        type=float,
        metavar="FACTOR",
        help="Aplica contraste no lineal/gamma (valor >= 0).",
    )
    filtros.add_argument(
        "--croma",
        type=int,
        nargs=3,
        metavar=("R", "G", "B"),
        help="Aplica croma eliminando el color RGB indicado (ej: --croma 0 255 1).",
    )
    filtros.add_argument(
        "--desplazar",
        type=int,
        nargs=2,
        metavar=("DX", "DY"),
        help="Desplaza la imagen en X e Y (ej: --desplazar 50 30).",
    )
    filtros.add_argument("--invertir", action="store_true", help="Invierte los colores de la imagen.")
    filtros.add_argument("--gris", action="store_true", help="Convierte la imagen a escala de grises (ponderado).")
    filtros.add_argument("--otro-gris", action="store_true", help="Convierte la imagen a escala de grises (media RGB).")
    filtros.add_argument(
        "--desenfoque",
        type=int,
        nargs="?",
        const=5,
        metavar="KERNEL",
        help="Aplica desenfoque con tamaño de kernel opcional (por defecto: 5).",
    )
    filtros.add_argument(
        "--rotar",
        type=int,
        choices=[90, 180, 270],
        help="Rota la imagen 90, 180 o 270 grados.",
    )
    filtros.add_argument(
        "--anular-canal",
        action="append",
        choices=["r", "g", "b", "R", "G", "B", "0", "1", "2"],
        help="Anula un canal de color (r/g/b o 0/1/2). Se puede repetir.",
    )
    filtros.add_argument("--bordes", action="store_true", help="Detecta bordes usando filtros de Sobel.")

    return parser


def main() -> None:
    parser = construir_parser()
    args = parser.parse_args()
    if args.interactivo:
        modo_interactivo()
    elif not args.entrada:
        parser.error("Debes indicar la ruta de la imagen de entrada o usar -i/--interactivo.")
    else:
        ejecutar_cli(args)

if __name__ == "__main__":
    main()