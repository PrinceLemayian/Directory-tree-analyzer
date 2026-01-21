# Directory Analyzer

## Overview

The **Directory Analyzer** is a Python command-line tool that recursively scans a directory and provides useful statistics about its contents. It is designed as a learning project to practice:

* Working with the filesystem in Python
* Recursive directory traversal
* Error handling when interacting with the operating system
* Collecting and summarizing data
* Writing professional documentation using **Markdown**

This documentation explains the project in a clear, structured way and includes **line‑by‑line and block‑by‑block explanations** of the Python code.

---

## Features

The analyzer performs the following tasks:

* Counts total files and folders
* Calculates the total size of all files
* Groups files by extension
* Identifies the 5 largest files
* Formats file sizes into human‑readable units
* Safely handles permission errors and OS-level issues

---

## Project Structure

```
analyzer.py
```

The entire project currently consists of a single Python script. Future improvements may introduce modules, configuration files, or tests.

---

## Requirements

* Python **3.8+** (recommended)
* Standard Library only (no external dependencies)

Libraries used:

* `pathlib`
* `sys`

---

## Usage

Run the script from the command line and pass the directory you want to analyze as an argument:

```bash
python analyzer.py <folder_path>
```

### Example

```bash
python analyzer.py /home/user/Documents
```

If no path is provided, or if the path is invalid, the program will exit with a helpful error message.

---

## Code Walkthrough (Detailed Explanations)

This section explains **every logical block** of the Python code in the order it executes.

---

### 1. Imports

```python
from pathlib import Path
import sys
```

**Explanation:**

* `pathlib.Path` provides an object‑oriented way to work with filesystem paths
* `sys` allows access to command‑line arguments (`sys.argv`) and program exit control

Using `pathlib` instead of `os` improves readability and cross‑platform compatibility.

---

### 2. Global State and Counters

```python
file_count = 0
folder_count = 0
total_size = 0
files_by_extension = {}
largest_files = []
```

**Explanation:**

These global variables store cumulative results during the directory scan:

* `file_count` – total number of files found
* `folder_count` – total number of directories found
* `total_size` – combined size of all files (in bytes)
* `files_by_extension` – maps file extensions to file counts
* `largest_files` – stores `(Path, size)` tuples for later sorting


---

### 3. Recursive Directory Scanner

```python
def scan(path):
    global file_count, folder_count, total_size, files_by_extension
```

**Explanation:**

* Defines a recursive function that scans a directory
* `global` allows the function to modify shared counters
* Each call processes one directory and then calls itself on subdirectories

---

### 4. Safe Directory Access

```python
    try:
        items = list(path.iterdir())
    except PermissionError:
        print("Permission denied:", path)
        return
```

**Explanation:**

* `Path.iterdir()` retrieves directory contents
* Wrapped in `try/except` because the OS may deny access
* If access fails, the function prints a warning and safely returns

This prevents crashes when scanning protected system directories.

---

### 5. File and Directory Processing Loop

```python
    for item in items:
```

Each item inside the directory is checked to determine whether it is a **file** or a **folder**.

---

### 6. File Handling Logic

```python
        if item.is_file():
            file_count += 1
```

**Explanation:**

* `is_file()` checks if the item is a regular file
* Increments the global file counter

---

### 7. File Size Collection

```python
            try:
                size = item.stat().st_size
                total_size += size
            except OSError:
                continue
```

**Explanation:**

* `stat().st_size` retrieves file size in bytes
* Wrapped in `try/except` because:

  * Files may be locked
  * Files may disappear during scanning
* `continue` skips problematic files safely

---

### 8. Tracking Largest Files

```python
            largest_files.append((item, size))
```

**Explanation:**

* Stores the file path and size as a tuple
* Sorting is deferred until scanning is complete for efficiency

---

### 9. File Extension Analysis

```python
            extension = item.suffix.lower()
            if extension == "":
                extension = "NO_EXTENSION"
            files_by_extension[extension] = files_by_extension.get(extension, 0) + 1
```

**Explanation:**

* `suffix` extracts the file extension
* Converted to lowercase for consistency
* Files without extensions are grouped under `NO_EXTENSION`
* The dictionary count is incremented safely using `.get()`

---

### 10. Directory Handling Logic

```python
        elif item.is_dir():
            folder_count += 1
            scan(item)
```

**Explanation:**

* `is_dir()` checks if the item is a directory
* Increments the folder counter
* Recursively scans the directory contents

This is the core of the recursive traversal.

---

### 11. Command‑Line Argument Validation

```python
if len(sys.argv) < 2:
    print("Usage: python analyzer.py <folder_path>")
    sys.exit(1)
```

**Explanation:**

* Ensures a directory path is provided
* Exits early with a helpful usage message

---

### 12. Path Validation

```python
start_path = Path(sys.argv[1])

if not start_path.exists():
    print("Error: Path does not exist.")
    sys.exit(1)

if not start_path.is_dir():
    print("Error: Path is not a directory.")
    sys.exit(1)
```

**Explanation:**

* Converts input into a `Path` object
* Verifies that the path exists
* Ensures the path is a directory before scanning

---

### 13. Sorting Largest Files

```python
largest_files.sort(key=lambda x: x[1], reverse=True)
top5 = largest_files[:5]
```

**Explanation:**

* Sorts files by size (largest first)
* Selects the top 5 entries

---

### 14. Human‑Readable Size Formatter

```python
def format_size(size):
    if size <= 0:
        return "0.00 B"

    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
```

**Explanation:**

* Converts raw byte counts into readable units
* Iteratively divides by 1024
* Stops when the appropriate unit is found

---

### 15. Final Output

```python
print("Files:", file_count)
print("Folders:", folder_count)
print("Total size (bytes):", total_size)
```

Outputs the raw scan results.

---

### 16. Extension Summary Output

```python
for extension, count in files_by_extension.items():
    print(f"{extension:8} -> {count} files")
```

**Explanation:**

* Iterates over extension statistics
* Formats output for readability

---

### 17. Largest Files Output

```python
for file, size in top5:
    print(f"{file} -> {format_size(size)}")
```

**Explanation:**

* Displays the largest files
* Uses `format_size()` for clarity

---

### 18. Summary Report

```python
print("
Summary:")
print(f"Total files:   {file_count}")
print(f"Total folders: {folder_count}")
print(f"Total size:    {format_size(total_size)}")
```

**Explanation:**

Provides a clean, human‑friendly summary of the scan results.

---

## License

This project is for educational purposes. You are free to modify, extend, and reuse it.

---

## Author

**Lemayian Prince**
