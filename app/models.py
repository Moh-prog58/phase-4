from app import db

# Hero Model
class Hero(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    alias = db.Column(db.String(100), nullable=True)
    powers = db.relationship('HeroPower', back_populates='hero', cascade='all, delete')

    def serialize(self):
        return {"id": self.id, "name": self.name, "alias": self.alias}

# Power Model
class Power(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200))
    heroes = db.relationship('HeroPower', back_populates='power', cascade='all, delete')

    def serialize(self):
        return {"id": self.id, "name": self.name, "description": self.description}

# Association Table
class HeroPower(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    hero_id = db.Column(db.Integer, db.ForeignKey('hero.id'), nullable=False)
    power_id = db.Column(db.Integer, db.ForeignKey('power.id'), nullable=False)
    hero = db.relationship('Hero', back_populates='powers')
    power = db.relationship('Power', back_populates='heroes')

    def serialize(self):
        return {"id": self.id, "hero": self.hero.name, "power": self.power.name}
