import logging

from invoke import task

from src.infra.consts.path_consts import ROOT_DIR
from src.infra.utils.log_utils import setup_logging

setup_logging(level=logging.INFO, detailed=True, to_file=False)
logger = logging.getLogger(__name__)


@task
def provide_dirs(_):
    """
    Создать основные директории проекта, если они ещё не существуют.
    """
    logger.info('Обеспечение состояния директорий проекта...')
    for dir_name in ['data/logs', 'docs', 'examples', 'scripts', 'tests', 'playground/notebooks']:
        (ROOT_DIR / dir_name).mkdir(parents=True, exist_ok=True)
        logger.debug(f'Обеспечено существование директории: {dir_name}.')
