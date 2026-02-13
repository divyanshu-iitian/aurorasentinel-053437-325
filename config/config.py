import os

def configure_logging():
    import logging
    
    logger = logging.getLogger('AuroraSentinel')
    logger.setLevel(logging.DEBUG)
    
    file_handler = logging.FileHandler(os.getenv('LOG_FILE', 'app.log'))
    file_handler.setLevel(logging.DEBUG)
    
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)
    
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    
    return logger

logger = configure_logging()