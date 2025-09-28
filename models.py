
from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, UniqueConstraint
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Player(Base):
    __tablename__ = 'players'
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    team = Column(String)
    matches = Column(Integer, nullable=False)
    runs = Column(Integer, nullable=False)
    average = Column(Float, nullable=False)
    __table_args__ = (UniqueConstraint('name', name='_player_name_uc'),)

class Team(Base):
    __tablename__ = 'teams'
    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)

class Match(Base):
    __tablename__ = 'matches'
    id = Column(Integer, primary_key=True)
    date = Column(Date)
    team1 = Column(String)
    team2 = Column(String)
    winner = Column(String)