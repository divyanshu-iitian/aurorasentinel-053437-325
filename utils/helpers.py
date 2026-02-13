# utils/helpers.py

import datetime

def get_current_time():
    """ Returns the current time """
    return datetime.datetime.now()

def format_date(date):
    """ Formats a date to a readable string """
    return date.strftime("%Y-%m-%d %H:%M:%S")

def calculate_age(birthdate):
    """ Calculates age from birthdate """
    today = get_current_time().today()
    return today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))

# utils/logging.py

import logging
from config.config import LOG_FILE

logging.basicConfig(filename=LOG_FILE, level=logging.INFO, format='%(asctime)s %(levelname)s:%(message)s')

def setup_logging():
    """ Sets up logging """
    logging.info("Logging initialized")

# main.py

from flask import Flask
from core.engine import initialize_engine
from api.routes import configure_routes

app = Flask(__name__)

def create_app():
    """ Creates the Flask application """
    app.config.from_object('config.config.Config')
    initialize_engine(app)
    configure_routes(app)
    return app

if __name__ == '__main__':
    setup_logging()
    app = create_app()
    app.run(debug=True)

# core/engine.py

from models import create_database_tables
from services import initialize_services

def initialize_engine(app):
    """ Initializes the engine """
    with app.app_context():
        create_database_tables()
        initialize_services()

# core/models.py

from typing import List, Optional
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Incident(Base):
    """ Incident model """
    __tablename__ = 'incidents'
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=False)
    location = Column(String, nullable=False)
    time = Column(DateTime, default=datetime.now)

class Resource(Base):
    """ Resource model """
    __tablename__ = 'resources'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    type = Column(String, nullable=False)
    availability = Column(Boolean, default=True)

# core/services.py

from models import Incident, Resource
from utils.helpers import get_current_time

def initialize_services():
    """ Initializes the services """
    # Simulate resource allocation logic
    allocate_resources()

def allocate_resources():
    """ Allocates resources based on incidents """
    recent_incidents = get_recent_incidents()
    for incident in recent_incidents:
        if incident.location == 'LocationA':
            allocate_resource('ResourceA', incident)
        elif incident.location == 'LocationB':
            allocate_resource('ResourceB', incident)

def get_recent_incidents():
    """ Retrieves recent incidents """
    # Simulate database query
    return [Incident(id=1, title='Fire', description='Minor fire at LocationA', location='LocationA', time=get_current_time()), Incident(id=2, title='Earthquake', description='Moderate earthquake at LocationB', location='LocationB', time=get_current_time())]

def allocate_resource(resource_name, incident):
    """ Allocates a resource to an incident """
    # Simulate database update
    resources = get_all_resources()
    for resource in resources:
        if resource.name == resource_name and resource.availability:
            resource.availability = False
            print(f'Allocating {resource_name} to incident {incident.id}')

def get_all_resources():
    """ Retrieves all available resources """
    # Simulate database query
    return [Resource(id=1, name='FireEngine', type='Firefighting', availability=True), Resource(id=2, name='Ambulance', type='Medical', availability=True)]