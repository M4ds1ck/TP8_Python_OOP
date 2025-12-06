# test_exercice2.py
from main_exercice2 import task_with_logging, task_with_error
from pathlib import Path

LOG = "log.txt"

# Nettoyer l'ancien log (optionnel)
try:
    Path(LOG).unlink()
except FileNotFoundError:
    pass

print("Testing task_with_logging")
task_with_logging("Serveur X", log_filename=LOG)
print("task_with_logging completed")

# Vérifier que le log contient des lignes attendues
with open(LOG, "r", encoding="utf-8") as f:
    content = f.read()
print("--- log.txt content ---")
print(content)
print("-----------------------")

print("Testing task_with_error (on attend une exception)")
try:
    task_with_error("Base Y", log_filename=LOG)
except RuntimeError as e:
    print(f"Caught exception as expected: {e}")

print("Après exception, vérifions le log (erreur doit être consignée)")
with open(LOG, "r", encoding="utf-8") as f:
    content2 = f.read()
print("--- log.txt content after error ---")
print(content2)
print("------------------------------------")
