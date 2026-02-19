# DeepSee

DeepSee is a recursive dependency visualizer for Debian-based systems.

It builds a readable tree of package dependencies using `apt` and prevents
infinite recursion caused by circular dependencies.

---

## Features

- Recursive dependency resolution
- Clean tree-style output
- Cycle detection
- Handles shared dependencies
- Designed for Debian-based systems (Ubuntu, Debian, etc.)

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/deepsee.git
cd deepsee
pip install .
```

Or install in editable mode for development:

```bash
pip install -e .
```

---

## Usage

```bash
deepsee <package-name>
```

Example:

```bash
deepsee nginx
```

Example output:

```
nginx
├── libc6
│   └── libgcc-s1
├── libcrypt1
│   └── libc6 (already shown)
└── nginx-common
```

---

## How It Works

DeepSee:

1. Uses `apt` to retrieve package dependencies
2. Recursively traverses the dependency graph
3. Tracks visited packages to prevent infinite loops
4. Prints a tree-style representation

---

## Testing

Run unit tests:

```bash
pytest
```

---

## Requirements

- Python 3.8+
- Debian-based system (Ubuntu, Debian)
- `apt` available in system

---

## Roadmap

- [ ] Add max depth flag
- [ ] Add JSON output mode
- [ ] Add ASCII fallback mode
- [ ] Add Graphviz export
- [ ] Improve performance for large graphs

---

## License

MIT License

---

## Author

Nipun Khajuria
