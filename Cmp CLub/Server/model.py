from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from config import db
from sqlalchemy.orm import relationship
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin


class Role(db.Model):
    __tablename__ = 'Role'
    id = Column(Integer, primary_key=True, autoincrement=True)
    role_name = Column(String, nullable= False)
    clients = relationship('Client', back_populates='role')


class Client(UserMixin, db.Model):
    __tablename__ = 'Client'

    id = Column(Integer, primary_key=True, autoincrement=True)
    login = Column(String(100), nullable=False)
    password = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False)
    role_id = Column(Integer, ForeignKey('Role.id'))
    role = relationship('Role', back_populates='clients')

    def check_password(self, password):
        return self.password == password

    def __repr__(self):
        return '<User {}>'.format(self.username)


class Rate(db.Model):
    __tablename__="Rate"

    id = Column(Integer, primary_key=True, autoincrement=True)
    rate_name = Column(String(100), nullable=False)
    desc = Column(String(100), nullable=False)
    rooms = relationship("Room", back_populates="room_rate_relationship")


class Room(db.Model):
    __tablename__="Room"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String,nullable=False)
    price = Column(Integer, nullable=False)
    img = Column(String, nullable=False)
    address = Column(String,nullable=False)
    room_rate = Column(Integer, ForeignKey('Rate.id'))
    room_rate_relationship = relationship("Rate", back_populates="rooms")  # Corrected here

    computer_in_room = Column(Integer,ForeignKey('Computer.id'))
    computer_room_relationship = relationship("Computer", back_populates="rooms")  # Assuming you have a "rooms" relationship in the Computer model


class Computer(db.Model):
    __tablename__ = 'Computer'

    id = Column(Integer, primary_key=True, autoincrement=True)
    processor = Column(String, nullable=True)
    videocard = Column(String, nullable=True)
    ram_volume = Column(Integer, nullable=True)
    rooms = relationship("Room", back_populates="computer_room_relationship")


class Session(db.Model):
    __tablename__ = 'Session'

    id = Column(Integer, primary_key=True, autoincrement=True)
    renter_id = Column(Integer, ForeignKey('Client.id'))
    renter = relationship("Client", back_populates="sessions")
    rented_room_id = Column(Integer, ForeignKey('Room.id'))
    rented_room = relationship("Room", back_populates="sessions")
    start_time = Column(DateTime, nullable=False)
    end_time = Column(DateTime, nullable=False)

    def __repr__(self):
        return '<Session {}>'.format(self.id)


Client.sessions = relationship("Session", back_populates="renter")
Room.sessions = relationship("Session", back_populates="rented_room")