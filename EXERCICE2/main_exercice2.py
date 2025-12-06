# main_exercice2.py
from datetime import datetime
from contextlib import ExitStack

class ConnectionManager:
    def __init__(self, service_name, log_file=None):
        """
        log_file: fichier ouvert en mode écriture/appending (objet fichier) ou None.
        Si fourni, ConnectionManager écrira les traces dans ce fichier, sinon print().
        """
        self.service_name = service_name
        self.log_file = log_file

    def _log(self, message):
        line = f"[{datetime.now()}] {message}\n"
        if self.log_file:
            try:
                self.log_file.write(line)
                self.log_file.flush()
            except Exception as e:
                # Si écriture dans le log échoue, on affiche quand même l'info pour debug
                print(f"Warning: impossible d'écrire dans le log: {e}")
                print(line, end="")
        else:
            print(line, end="")

    def __enter__(self):
        self._log(f"Connexion à {self.service_name} établie.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type:
            self._log(f"Erreur détectée : {exc_type.__name__} — {exc_value}")
        self._log(f"Déconnexion de {self.service_name}.")


def task_with_logging(service_name, log_filename="log.txt"):
    """
    Ouvre le fichier de log, crée la connexion (qui écrit dans le log),
    effectue une tâche simulée, et garantit la fermeture en cas d'erreur.
    """
    with ExitStack() as stack:
        # ouvrir avec encoding explicite
        log = stack.enter_context(open(log_filename, "a", encoding="utf-8"))
        conn = stack.enter_context(ConnectionManager(service_name, log_file=log))
        # écrire la trace de la tâche
        try:
            log.write(f"[{datetime.now()}] Tâche effectuée sur {conn.service_name}\n")
            log.flush()
        except Exception as e:
            # journaliser la panne d'écriture et remonter si nécessaire
            print(f"Erreur écriture log dans task_with_logging: {e}")
            raise


def task_with_error(service_name, log_filename="log.txt"):
    """
    Même principe mais on provoque une exception : ExitStack + ConnectionManager assurent
    la fermeture et l'écriture d'erreur dans le log.
    """
    with ExitStack() as stack:
        log = stack.enter_context(open(log_filename, "a", encoding="utf-8"))
        conn = stack.enter_context(ConnectionManager(service_name, log_file=log))
        # simulateur d'erreur
        raise RuntimeError("Erreur de traitement")
