# Smart Sorter

Smart Sorter is a Python program that automatically organizes files in the Downloads folder based on their extensions.

Files are sorted into the following categories:

- Images
- Documents
- Archives
- Code
- Media

If a file with the same name already exists, the program creates a new filename to avoid overwriting it.

## Installation

```bash
pip install watchdog
```

## Usage

```bash
python sorter.py
```

Press `Ctrl + C` to stop the program.

## Tests

```bash
pip install pytest
pytest -v
```