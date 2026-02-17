import logging


class ColorFormatter(logging.Formatter):
    """
    Объект цветного форматирования логов при выводе в консоль.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.content_format = kwargs.get('fmt')
        self.date_format = kwargs.get('datefmt')

        self.level_formatters: None | dict = None
        self.default_level_formatter = logging.Formatter(fmt=self.content_format, datefmt=self.date_format)

        self._init_formatters()

    COLORS = {
        'cian': '\x1b[33;36m',
        'yellow': '\x1b[33;20m',
        'red': '\x1b[31;20m',
        'bold_red': '\x1b[31;1m',
    }
    reset_color = '\x1b[0m'

    FORMATS = {
        logging.DEBUG: 'cian',
        logging.INFO: 'cian',
        logging.WARNING: 'yellow',
        logging.ERROR: 'red',
        logging.CRITICAL: 'bold_red',
    }

    def format(self, record):
        level = record.levelno
        formatter = self.level_formatters.get(level, self.default_level_formatter)
        return formatter.format(record)

    def _init_formatters(self):
        self.level_formatters = {}
        for level, color_key in self.FORMATS.items():
            fmt = self.content_format
            if color_key in self.COLORS:
                fmt = self.COLORS[color_key] + self.content_format + self.reset_color

            self.level_formatters[level] = logging.Formatter(fmt, datefmt=self.date_format)
