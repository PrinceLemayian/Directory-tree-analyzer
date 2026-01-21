from pathlib import Path
import sys

file_count = 0
folder_count = 0
total_size = 0
files_by_extension = {}
largest_files = []

def scan(path):
    global file_count, folder_count, total_size, files_by_extension
    
    try:
        items = list(path.iterdir())
    except PermissionError:
        print("Permission denied:", path)
        return
    
    for item in items:
        if item.is_file():
            file_count += 1
            
            # file size functionality
            try:
                size = item.stat().st_size
                total_size += size
            except OSError:
                continue 
            
            # track largest files
            largest_files.append((item, size))
            
            # file extension functionality
            extension = item.suffix.lower()
            if extension == "":
                extension = "NO_EXTENSION"
            files_by_extension[extension] = files_by_extension.get(extension, 0) + 1
                
        elif item.is_dir():
            folder_count += 1
            scan(item)
            
if len(sys.argv) < 2:
    print("Usage: python analyzer.py <folder_path>")
    sys.exit(1)
start_path = Path(sys.argv[1])

if not start_path.exists():
    print("Error: Path does not exist.")
    sys.exit(1)
    
if not start_path.is_dir():
    print("Error: Path is not a directory.")
    sys.exit(1)
    
scan(start_path)

# sort and get top 5
largest_files.sort(key=lambda x: x[1], reverse=True)
top5 = largest_files[:5]

# Converting bytes into more human-readable format
def format_size(size):
    if size <= 0:
        return "0.00 B"
    
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024


print("Files:", file_count)
print("Folders:", folder_count)
print("Total size (bytes):", total_size)
print("\nFiles by extension:")
for extension, count in files_by_extension.items():
    print(f"{extension:8} -> {count} files")

print("\nLargest 5 files:")
for file, size in top5:
    print(f"{file} -> {format_size(size)}")

print("\nSummary:")
print(f"Total files:   {file_count}")
print(f"Total folders: {folder_count}")
print(f"Total size:    {format_size(total_size)}")
