import streamlit as st
import pandas as pd
import json
from datetime import *

class Resource:
    """Los recursos"""
    def __init__(self, id, name, state):
        self.id = id
        self.name = name
        self.state = state

    def to_dictionary(self):
        return {
            'id': self.id,
            'name': self.name,
            'state': self.state
        }
    
    def from_dictionary(self, data):
        recurso = Resource(
            id=data['id'],
            name=data['name'],
            state=data['state']
        )

class Event:
    """Los eventos"""
    def __init__(self, nombre, start: datetime, end: datetime):
        self.nombre = nombre
        self.start = start
        self.end = end

    def to_dictionary(self):
        return {
            'nombre': self.nombre,
            'inicio': self.start.isoformat(),
            'fin': self.end.isoformat()
        }