import logging
from logging.handlers import RotatingFileHandler
import os

class Logger:
    """
    A reusable logger class with rotating file support.
    Keeps up to 5 log files and deletes the oldest automatically.
    """

    _loggers = {}   # cache to avoid creating multiple handlers for same name

    @classmethod
    def get_logger(cls,
                   name: str = "app",
                   log_dir: str = "logs",
                   log_file: str = "app.log",
                   max_bytes: int = 1_000_000,  # 1 MB per file
                   backup_count: int = 5,
                   level: int = logging.INFO) -> logging.Logger:

        # Return existing logger if already created
        if name in cls._loggers:
            return cls._loggers[name]

        # Create log directory if it doesn't exist
        os.makedirs(log_dir, exist_ok=True)
        log_path = os.path.join(log_dir, log_file)

        # Create logger
        logger = logging.getLogger(name)
        logger.setLevel(level)
        logger.propagate = False  # Prevent double logging if root logger is set

        # Create rotating file handler
        handler = RotatingFileHandler(
            filename=log_path,
            maxBytes=max_bytes,
            backupCount=backup_count
        )

        # Create formatter
        formatter = logging.Formatter(
            "%(asctime)s | %(name)s | %(levelname)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        handler.setFormatter(formatter)

        # Add handler to logger
        logger.addHandler(handler)

        # Optional: also log to console
        console = logging.StreamHandler()
        console.setFormatter(formatter)
        logger.addHandler(console)

        cls._loggers[name] = logger
        return logger
