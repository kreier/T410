# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2026-12-27

### Added
- Documented project status and Raspberry Pi 1B hardware constraints (single-core ARMv6, limited RAM), keeping the project open for future lightweight work.
- Documented `software/mandelbrot.py` in `README.md` and `docs/index.md`.
- Added `CHANGELOG.md` for release tracking.
- Added Python and Jekyll ignore rules to `.gitignore`.

### Changed
- Refactored `software/mandelbrot.py` with a shebang, docstring, `render_mandelbrot()` function, and `if __name__ == '__main__':` guard.
- Updated `README.md` and `docs/index.md` to fix the `wpa_supplicant.conf` typo, replace the broken `../aisvn` relative link with a GitHub URL, format bare links, and note that Raspbian Buster is EOL.
- Fixed Liquid title rendering order in `docs/_layouts/default.html` and added `title`/`description` to `docs/_config.yml`.
- Updated the stylesheet header comment in `docs/assets/css/style.scss` from `T110` to `T410`.

### Removed
- Removed deprecated Universal Analytics (`UA-`) configuration from `docs/_config.yml` and `docs/_layouts/default.html`.
- Removed duplicate `docs/README.md` and unused `docs/assets/css/style_simple.scss` and `docs/assets/css/style_reference.scss`.
