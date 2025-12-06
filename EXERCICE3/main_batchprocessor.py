# main_batchprocessor.py
import csv
from datetime import datetime

class BatchProcessor:
    def __init__(self, csv_filename, log_filename="journal.log", processor=None):
        """
        csv_filename: chemin du CSV d'entrée
        log_filename: chemin du journal
        processor: fonction callable(line:list[str]) -> any ; par défaut transforme en upper()
        """
        self.csv_filename = csv_filename
        self.log_filename = log_filename
        self.processor = processor or (lambda line: [item.upper() for item in line])

    def __enter__(self):
        # ouvrir le CSV
        try:
            self.csv_file = open(self.csv_filename, "r", newline='', encoding="utf-8")
        except Exception as e:
            print(f"Erreur ouverture CSV '{self.csv_filename}': {e}")
            raise

        # ouvrir le log ; si échec, fermer le csv ouvert précédemment
        try:
            self.log_file = open(self.log_filename, "a", encoding="utf-8")
        except Exception as e:
            try:
                self.csv_file.close()
            except Exception:
                pass
            print(f"Erreur ouverture log '{self.log_filename}': {e}")
            raise

        self.csv_reader = csv.reader(self.csv_file)
        # écrire le début du traitement (avec flush)
        try:
            self.log_file.write(f"[{datetime.now()}] Début du traitement du fichier {self.csv_filename}\n")
            self.log_file.flush()
        except Exception as e:
            print(f"Warning: impossible d'écrire le début du log: {e}")
        return self

    def process(self, stop_on_error=True):
        """
        Parcourt le CSV et applique self.processor à chaque ligne.
        Si stop_on_error True -> remonte l'exception après journalisation.
        """
        for idx, line in enumerate(self.csv_reader, start=1):
            try:
                result = self.processor(line)
                print(f"Traitement de la ligne {idx} : {line} -> {result}")
                try:
                    self.log_file.write(f"[{datetime.now()}] Ligne traitée ({idx}): {line}\n")
                    self.log_file.flush()
                except Exception as e:
                    # journalisation d'échec d'écriture, puis remonter si nécessaire
                    print(f"Erreur écriture log pour la ligne {idx}: {e}")
                    # log failure is a secondary failure — but we still decide to raise
                    raise
            except Exception as e:
                # journaliser l'erreur de traitement
                try:
                    self.log_file.write(f"[{datetime.now()}] Erreur traitement ligne {idx}: {e}\n")
                    self.log_file.flush()
                except Exception as log_exc:
                    print(f"Erreur écriture log lors d'une exception: {log_exc}")
                if stop_on_error:
                    raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        # essayer d'enregistrer l'exception s'il y en a une (sans écraser)
        try:
            if exc_type:
                try:
                    self.log_file.write(f"[{datetime.now()}] Erreur détectée : {exc_type.__name__} - {exc_val}\n")
                    self.log_file.flush()
                except Exception as e:
                    print(f"Warning: impossible d'écrire l'erreur dans le log: {e}")
        finally:
            # fermer proprement les fichiers (chaque close protégé)
            try:
                self.csv_file.close()
            except Exception:
                pass
            try:
                # écrire la fin du traitement (si possible)
                try:
                    self.log_file.write(f"[{datetime.now()}] Fin du traitement du fichier {self.csv_filename}\n")
                    self.log_file.flush()
                except Exception:
                    pass
                self.log_file.close()
            except Exception:
                pass
