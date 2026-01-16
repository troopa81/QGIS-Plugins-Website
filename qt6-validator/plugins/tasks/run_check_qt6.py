from celery import shared_task
from celery.utils.log import get_task_logger
import subprocess
import os

logger = get_task_logger(__name__)

@shared_task
def run_qgis_script(plugin_path: str):
    script_path = "/usr/local/bin/pyqt5_to_pyqt6.py"
    log_file = "/web/shared/script.log"

    command = [script_path, plugin_path, "--dry_run"]

    logger.info('runnning script chech qt6 script')

    try:
        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        logs = result.stdout.decode() + result.stderr.decode()
        logger.info('logs : {}'.format(logs))
    except subprocess.CalledProcessError as e:
        return f"Erreur lors de l'exécution du script : {e.stderr.decode()}"

    
