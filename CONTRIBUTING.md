# Contributing

1. Fork and create a branch: `git checkout -b feat/short-description`.
2. `pip install -e ".[dev]"`
3. Make changes with tests. Run `ruff check . && ruff format . && pytest`.
4. Use Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
5. Open a pull request using the template. CI must be green.

New detectors subclass `Detector` in `src/sensorguard/detectors.py`, implement
`_baseline` and `_learn`, and register in `build_detector`.
