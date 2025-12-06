# test.py
from main_exercice1 import TempFileWriter, temp_file, write_multiple_files
from pathlib import Path

print("Testing TempFileWriter")
with TempFileWriter() as f:
    f.write("Contenu temporaire pour test\n")
print("TempFileWriter test completed.")

print("Testing temp_file context manager")
with temp_file() as f:
    f.write("Autre contenu pour test\n")
print("temp_file test completed.")

print("Testing write_multiple_files function")
write_multiple_files()
for p in ["a.txt", "b.txt", "c.txt"]:
    if Path(p).exists():
        print(f"File {p} created successfully")
    else:
        print(f"File {p} missing")
print("write_multiple_files test completed.")
