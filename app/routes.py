from flask import Blueprint, jsonify
from .models import Hero, Power, HeroPower
from . import db

bp = Blueprint('api', __name__)

@bp.route('/heroes', methods=['GET'])
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([hero.to_dict() for hero in heroes])

@bp.route('/powers', methods=['GET'])
def get_powers():
    powers = Power.query.all()
    return jsonify([power.to_dict() for power in powers])

@bp.route('/hero_powers', methods=['GET'])
def get_hero_powers():
    hp = HeroPower.query.all()
    return jsonify([h.to_dict() for h in hp])
