import unittest

from software import mandelbrot


class TestMandelbrot(unittest.TestCase):
    def test_default_dimensions(self):
        lines = mandelbrot.render_mandelbrot()
        self.assertEqual(len(lines), mandelbrot.HEIGHT)
        self.assertTrue(all(len(line) == mandelbrot.WIDTH for line in lines))

    def test_console_80x25_dimensions(self):
        lines = mandelbrot.render_mandelbrot(width=80, height=25)
        self.assertEqual(len(lines), 25)
        self.assertTrue(all(len(line) == 80 for line in lines))

    def test_invalid_dimensions_raise(self):
        with self.assertRaises(ValueError):
            mandelbrot.render_mandelbrot(width=0, height=10)
        with self.assertRaises(ValueError):
            mandelbrot.render_mandelbrot(width=10, height=-1)

    def test_parse_args_overrides(self):
        args = mandelbrot.parse_args(['--width', '80', '--height', '25'])
        self.assertEqual(args.width, 80)
        self.assertEqual(args.height, 25)

    def test_docs_stay_in_sync_with_readme(self):
        with open('README.md', encoding='utf-8') as f:
            readme = f.read()
        with open('docs/index.md', encoding='utf-8') as f:
            docs_index = f.read()

        expected = (
            readme.replace('docs/T410_2019.jpg', 'T410_2019.jpg')
            .replace('docs/RPi-T410.jpg', 'RPi-T410.jpg')
            .replace(
                '[software/mandelbrot.py](software/mandelbrot.py)',
                '[`software/mandelbrot.py`](https://github.com/kreier/T410/blob/main/software/mandelbrot.py)',
            )
        )
        self.assertEqual(docs_index, expected, 'docs/index.md is out of sync with README.md')


if __name__ == '__main__':
    unittest.main()
