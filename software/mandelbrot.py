#!/usr/bin/env python3
"""Render an ASCII Mandelbrot set to stdout for lightweight terminals."""

MIN_X = -2.0
MAX_X = 1.0
WIDTH = 60
HEIGHT = 28
ASPECT_RATIO = 2
CHARS = ' .,-:;i+hHM$*#@ '


def render_mandelbrot(
    min_x=MIN_X,
    max_x=MAX_X,
    width=WIDTH,
    height=HEIGHT,
    aspect_ratio=ASPECT_RATIO,
    chars=CHARS,
):
    """Return lines of an ASCII Mandelbrot set."""
    y_scale = (max_x - min_x) * (float(height) / width) * aspect_ratio
    lines = []

    for y in range(height):
        line = ''
        for x in range(width):
            c = complex(min_x + x * (max_x - min_x) / width, y * y_scale / height - y_scale / 2)
            z = c
            for char in chars:
                if abs(z) > 2:
                    break
                z = z * z + c
            line += char
        lines.append(line)

    return lines


def main():
    for line in render_mandelbrot():
        print(line)


if __name__ == '__main__':
    main()
