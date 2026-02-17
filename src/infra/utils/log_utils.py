import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

from src.infra.consts.path_consts import ROOT_DIR
from src.infra.log_formatting.color_formatter import ColorFormatter


def setup_logging(level=logging.INFO, detailed=False, to_file=True, log_dir='data/logs'):
    """
    Настроить систему логирования приложения.
    :param level: Уровень логирования.
    :param detailed: Добавлять в вывод имя файла, имя функции и номер строки.
    :param to_file: Записывать логи также в файл.
    :param log_dir: Относительный путь к папке с лог-файлами.
    """
    details_format = '%(filename)s:%(funcName)s:%(lineno)d|' if detailed else ''
    log_format = f'%(asctime)s.%(msecs)03d |%(levelname)-8s|{details_format}>> %(message)s'
    datetime_format = '%Y-%m-%d %H:%M:%S'

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(ColorFormatter(fmt=log_format, datefmt=datetime_format))

    handlers = [console_handler]

    if to_file:
        log_dir = ROOT_DIR / Path(log_dir)
        log_dir.mkdir(parents=True, exist_ok=True)

        file_formatter = logging.Formatter(fmt=log_format, datefmt=datetime_format)

        file_handler = RotatingFileHandler(log_dir / 'app.log', maxBytes=3 * 1024 * 1024, encoding='utf-8')
        file_handler.setFormatter(file_formatter)
        handlers.append(file_handler)

    logging.basicConfig(
        level=level,
        handlers=handlers,
    )
