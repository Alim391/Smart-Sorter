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
git clone https://github.com/Alim391/Smart-Sorter.git
cd Smart-Sorter
pip install -r requirements.txt
```

## Usage

The program watches the `Downloads` folder in your home directory and sorts every new file that appears there.

```bash
python sorter.py
```

Press `Ctrl + C` to stop the program.

## Tests

```bash
python -m pytest -v
```
