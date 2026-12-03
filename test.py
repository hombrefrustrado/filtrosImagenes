import os
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
from PIL import Image

import main as app


class TestConstruirParser(unittest.TestCase):
    def setUp(self) -> None:
        self.parser = app.construir_parser()

    def test_defaults(self) -> None:
        args = self.parser.parse_args(["foto.png"])
        self.assertEqual(args.entrada, "foto.png")
        self.assertFalse(args.interactivo)
        self.assertIsNone(args.output)
        self.assertFalse(args.show)
        self.assertIsNone(args.brillo)
        self.assertIsNone(args.contraste)
        self.assertIsNone(args.contraste_mejorado)
        self.assertIsNone(args.croma)
        self.assertIsNone(args.desplazar)
        self.assertFalse(args.invertir)
        self.assertFalse(args.gris)
        self.assertFalse(args.otro_gris)
        self.assertIsNone(args.desenfoque)
        self.assertIsNone(args.rotar)
        self.assertIsNone(args.anular_canal)
        self.assertFalse(args.bordes)

    def test_flags_basicos(self) -> None:
        args = self.parser.parse_args(
            ["img.jpg", "-i", "-o", "out.png", "--show", "--invertir", "--gris", "--otro-gris", "--bordes"]
        )
        self.assertEqual(args.entrada, "img.jpg")
        self.assertTrue(args.interactivo)
        self.assertEqual(args.output, "out.png")
        self.assertTrue(args.show)
        self.assertTrue(args.invertir)
        self.assertTrue(args.gris)
        self.assertTrue(args.otro_gris)
        self.assertTrue(args.bordes)

    def test_brillo_y_contrastes(self) -> None:
        args = self.parser.parse_args(
            ["img.jpg", "--brillo", "-30", "--contraste", "1.5", "--contraste-mejorado", "0.8"]
        )
        self.assertEqual(args.brillo, -30)
        self.assertAlmostEqual(args.contraste, 1.5)
        self.assertAlmostEqual(args.contraste_mejorado, 0.8)

    def test_croma_y_desplazar(self) -> None:
        args = self.parser.parse_args(["img.jpg", "--croma", "0", "255", "1", "--desplazar", "10", "20"])
        self.assertEqual(args.croma, [0, 255, 1])
        self.assertEqual(args.desplazar, [10, 20])

    def test_desenfoque_por_defecto_y_personalizado(self) -> None:
        args_default = self.parser.parse_args(["img.jpg", "--desenfoque"])
        self.assertEqual(args_default.desenfoque, 5)

        args_custom = self.parser.parse_args(["img.jpg", "--desenfoque", "9"])
        self.assertEqual(args_custom.desenfoque, 9)

    def test_rotar_valido_e_invalido(self) -> None:
        for angulo in (90, 180, 270):
            args = self.parser.parse_args(["img.jpg", "--rotar", str(angulo)])
            self.assertEqual(args.rotar, angulo)

        with self.assertRaises(SystemExit):
            self.parser.parse_args(["img.jpg", "--rotar", "45"])

    def test_anular_canal_repetible_e_invalido(self) -> None:
        args = self.parser.parse_args(["img.jpg", "--anular-canal", "r", "--anular-canal", "2"])
        self.assertEqual(args.anular_canal, ["r", "2"])

        with self.assertRaises(SystemExit):
            self.parser.parse_args(["img.jpg", "--anular-canal", "x"])


class TestEjecutarCLI(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.input_path = os.path.join(self.tmp_dir.name, "entrada.png")
        self.output_path = os.path.join(self.tmp_dir.name, "salida.png")

        # Imagen RGB sintetica 10x12 con un pixel verde puro para probar croma
        arr = np.full((10, 12, 3), [100, 150, 200], dtype=np.uint8)
        arr[0, 0] = [0, 255, 1]
        arr[5:, :, :] = [20, 40, 60]
        Image.fromarray(arr).save(self.input_path)
        self.parser = app.construir_parser()

    def tearDown(self) -> None:
        self.tmp_dir.cleanup()

    def _run_cli(self, extra_args: list[str]) -> np.ndarray:
        args = self.parser.parse_args([self.input_path, *extra_args, "-o", self.output_path])
        app.ejecutar_cli(args)
        self.assertTrue(os.path.isfile(self.output_path))
        return np.array(Image.open(self.output_path))

    def test_todos_los_filtros_individuales(self) -> None:
        casos = [
            (["--brillo", "20"], (10, 12, 3)),
            (["--contraste", "1.2"], (10, 12, 3)),
            (["--contraste-mejorado", "1.5"], (10, 12, 3)),
            (["--croma", "0", "255", "1"], (10, 12, 4)),
            (["--desplazar", "3", "4"], (14, 15, 3)),
            (["--invertir"], (10, 12, 3)),
            (["--gris"], (10, 12)),
            (["--otro-gris"], (10, 12)),
            (["--desenfoque"], (10, 12, 3)),
            (["--desenfoque", "3"], (10, 12, 3)),
            (["--rotar", "90"], (12, 10, 3)),
            (["--anular-canal", "r"], (10, 12, 3)),
            (["--anular-canal", "1"], (10, 12, 3)),
            (["--bordes"], (10, 12)),
        ]
        for extra_args, expected_shape in casos:
            with self.subTest(args=extra_args):
                result = self._run_cli(extra_args)
                self.assertEqual(result.shape, expected_shape)

    def test_anular_varios_canales(self) -> None:
        result = self._run_cli(["--anular-canal", "r", "--anular-canal", "b"])
        self.assertTrue(np.all(result[:, :, 0] == 0))
        self.assertTrue(np.all(result[:, :, 2] == 0))
        self.assertFalse(np.all(result[:, :, 1] == 0))

    def test_contraste_mejorado_negativo_lanza_error(self) -> None:
        args = self.parser.parse_args([self.input_path, "--contraste-mejorado", "-1"])
        with self.assertRaises(ValueError):
            app.ejecutar_cli(args)

    def test_show_llama_mostrar_imagen(self) -> None:
        args = self.parser.parse_args([self.input_path, "--gris", "--show"])
        with patch.object(app, "mostrar_imagen") as mock_show:
            app.ejecutar_cli(args)
            mock_show.assert_called_once()

    def test_main_interactivo_y_sin_argumentos(self) -> None:
        with patch("sys.argv", ["main.py", "-i"]), patch.object(app, "modo_interactivo") as mock_inter:
            app.main()
            mock_inter.assert_called_once()

        with patch("sys.argv", ["main.py"]):
            with self.assertRaises(SystemExit):
                app.main()


if __name__ == "__main__":
    unittest.main()
