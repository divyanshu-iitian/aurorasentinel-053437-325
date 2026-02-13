import logging
from logging.handlers import RotatingFileHandler

def configure_logging():
    """
    Configures the logging settings for AuroraSentinel.
    
    Returns:
        logger: A configured logger object.
    """
    # Create a logger object
    logger = logging.getLogger('AuroraSentinel')
    logger.setLevel(logging.DEBUG)  # Set the log level to DEBUG
    
    # Create a file handler which logs even debug messages
    fh = RotatingFileHandler('app.log', maxBytes=1024 * 1024 * 5, backupCount=5)
    fh.setLevel(logging.DEBUG)
    
    # Create a console handler with a higher log level
    ch = logging.StreamHandler()
    ch.setLevel(logging.ERROR)
    
    # Create formatter and add it to the handlers
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    fh.setFormatter(formatter)
    ch.setFormatter(formatter)
    
    # Add the handlers to the logger
    logger.addHandler(fh)
    logger.addHandler(ch)
    
    return logger

# Configure and get the logger instance
logger = configure_logging()