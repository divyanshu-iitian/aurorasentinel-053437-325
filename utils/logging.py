# aurorasentinel_logging.py

import logging

def configure_logging():
    """
    Configure logging module for error tracking and monitoring.
    
    This function sets up a basic configuration for the logging system,
    which will log error messages to both console and file output.
    """
    # Create a logger object
    logger = logging.getLogger('AuroraSentinel')
    logger.setLevel(logging.ERROR)  # Set the logging level to ERROR

    # Create a formatter to format the log messages
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    # Create a console handler and set its level and formatter
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.ERROR)
    console_handler.setFormatter(formatter)

    # Create a file handler and set its level and formatter
    file_handler = logging.FileHandler('error.log')
    file_handler.setLevel(logging.ERROR)
    file_handler.setFormatter(formatter)

    # Add the handlers to the logger
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger

# Usage example
logger = configure_logging()
logger.error("This is an error message")