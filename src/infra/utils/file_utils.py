import json
import logging
import re
from pathlib import Path
from typing import Any, Optional, Union

logger = logging.getLogger(__name__)


def scan_subdirectories(path: str | Path) -> Optional[list[Path]]:
    """
    Получить список путей к поддиректориям в указанной директории.
    :param path: Путь к директории для сканирования.
    :return: Список путей к поддиректориям или None в случае ошибки.
    """
    try:
        path_obj = path if isinstance(path, Path) else Path(path)
        return [entry_path for entry_path in path_obj.iterdir() if entry_path.is_dir()]
    except FileNotFoundError:
        logger.error(f'Директория {path} не найдена.')
    except PermissionError:
        logger.error(f'Нет прав на доступ к директории {path}.')

    return None


def sanitize_filename(
    filename: str,
    replacement: str = '_',
    max_length: int = 240,
) -> str:
    """
    Обеспечить валидность имени файла.
    :param filename: Имя файла.
    :param replacement: Символ, который будет применяться для замены.
    :param max_length: Максимальная длина имени файла.
    :return: Валидное имя файла.
    """
    if not filename or not filename.strip():
        return f'unnamed{replacement}file'

    # Замена запрещённых символов
    forbidden = r'[\x00-\x1f<>:"/\\|?*]'
    name = re.sub(forbidden, replacement, filename)

    # Удаление ведущих/завершающих пробелов, точек и символов замены
    name = name.strip(f' .{replacement}')

    # Схлопывание множественных точек в одну
    name = re.sub(r'\.+', '.', name)

    # Защита от зарезервированных имён Windows
    stem = name.rsplit('.', 1)[0].upper() if '.' in name else name.upper()
    reserved = {
        'CON',
        'PRN',
        'AUX',
        'NUL',
        'COM0',
        'COM1',
        'COM2',
        'COM3',
        'COM4',
        'COM5',
        'COM6',
        'COM7',
        'COM8',
        'COM9',
        'LPT0',
        'LPT1',
        'LPT2',
        'LPT3',
        'LPT4',
        'LPT5',
        'LPT6',
        'LPT7',
        'LPT8',
        'LPT9',
    }

    if stem in reserved or stem.startswith(tuple(reserved)):
        name = f'{name}{replacement}file'

    # Ограничение длины с максимально возможным сохранением расширения
    if len(name) > max_length:
        if '.' not in name:
            name = name[:max_length]
        else:
            name_part, ext_part = name.rsplit('.', 1)
            ext_part = f'.{ext_part}'
            ext_len = len(ext_part)

            if ext_len >= max_length:
                name = ext_part[:max_length]
            else:
                available = max_length - ext_len
                name = name_part[:available] + ext_part

    # Защита от окончательно пустого результата
    return name or f'unnamed{replacement}file'


def save_json_file(file_path: Union[str, Path], data: Any, ensure_ascii: bool = False, encoding_cls=None):
    """
    Сохранить данные в JSON файл.
    :param file_path: Путь к файлу, в который будут сохранены данные.
    :param data: Данные для сохранения в формате JSON.
    :param encoding_cls: Класс для сериализации.
    :param ensure_ascii: Если False, сохраняет символы в исходной кодировке, иначе в ASCII. По умолчанию False.
    """
    with Path.open(file_path, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=ensure_ascii, indent=4, cls=encoding_cls)


def load_json_file(file_path: Union[str, Path]) -> Any:
    """
    Загрузить данные из JSON файла.
    :param file_path: Путь к JSON файлу.
    :return: Данные, загруженные из JSON файла.
    """
    with Path.open(file_path, 'r', encoding='utf-8-sig') as file:
        return json.load(file)
