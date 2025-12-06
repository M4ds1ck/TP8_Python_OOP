# main_exercice1.py
from pathlib import Path
from contextlib import contextmanager, ExitStack

class TempFileWriter:
    def __enter__(self):
        self.filepath = Path("temp.txt")
        self.f = self.filepath.open("w")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.f.close()
        self.filepath.unlink()

@contextmanager
def temp_file():
    path = Path("temp.txt")
    f = path.open("w")
    try:
        yield f
    finally:
        f.close()
        path.unlink()

paths = ["a.txt", "b.txt", "c.txt"]

def write_multiple_files():
    with ExitStack() as stack:
        files = [stack.enter_context(open(p, "w")) for p in paths]
        for f in files:
            f.write("test\n")
