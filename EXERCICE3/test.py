from main_batchprocessor import BatchProcessor
import csv
from pathlib import Path

csv_filename = "operations.csv"
log_filename = "journal.log"

try:
    Path(log_filename).unlink()
except Exception:
    pass

with open(csv_filename, "w", newline='', encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["operation", "value"])
    writer.writerow(["add", "10"])
    writer.writerow(["subtract", "5"])
    writer.writerow(["multiply", "3"])
    writer.writerow(["divide", "2"])
    writer.writerow(["unknown", "1"])

def processor(line):
    if len(line) < 2:
        raise ValueError("Ligne invalide")
    op = line[0].strip().lower()
    val_str = line[1].strip()
    if op == "operation" or val_str.lower() == "value":
        return "header"
    try:
        val = float(val_str)
    except ValueError:
        raise ValueError(f"valeur non numérique: {val_str}")
    if op == "add":
        result = val + 5
    elif op == "subtract":
        result = val - 2
    elif op == "multiply":
        result = val * 10
    elif op == "divide":
        result = val / 2
    else:
        raise ValueError(f"Opération inconnue: {op}")
    print(f"Traitement {op}({val}) -> {result}")
    return result

with BatchProcessor(csv_filename, log_filename, processor=processor) as bp:
    try:
        bp.process(stop_on_error=False)
    except Exception as e:
        print(f"Exception capturée: {e}")

print("Test terminé")

with open(log_filename, "r", encoding="utf-8") as f:
    print(f.read())
