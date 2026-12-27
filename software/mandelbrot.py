#!/usr/bin/env python3
"""Render an ASCII Mandelbrot set to stdout for lightweight terminals."""

import argparse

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
    if width <= 0 or height <= 0:
        raise ValueError('width and height must be positive integers')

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


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description='Render an ASCII Mandelbrot set in the terminal.')
    parser.add_argument('--width', type=int, default=WIDTH, help=f'output width in characters (default: {WIDTH})')
    parser.add_argument('--height', type=int, default=HEIGHT, help=f'output height in rows (default: {HEIGHT})')
    parser.add_argument('--min-x', type=float, default=MIN_X, help=f'minimum real coordinate (default: {MIN_X})')
    parser.add_argument('--max-x', type=float, default=MAX_X, help=f'maximum real coordinate (default: {MAX_X})')
    parser.add_argument(
        '--aspect-ratio',
        type=float,
        default=ASPECT_RATIO,
        help=f'character height/width aspect ratio (default: {ASPECT_RATIO})',
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    for line in render_mandelbrot(
        min_x=args.min_x,
        max_x=args.max_x,
        width=args.width,
        height=args.height,
        aspect_ratio=args.aspect_ratio,
    ):
        print(line)


if __name__ == '__main__':
    main()
