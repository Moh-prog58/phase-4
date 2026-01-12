from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///superheroes.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    from models import Hero, Power, HeroPower

    # Routes
    @app.route('/')
    def home():
        return "Welcome to the Superheroes API!"

    @app.route('/heroes', methods=['GET'])
    def get_heroes():
        heroes = Hero.query.all()
        return jsonify([hero.serialize() for hero in heroes])

    @app.route('/powers', methods=['GET'])
    def get_powers():
        powers = Power.query.all()
        return jsonify([power.serialize() for power in powers])

    @app.route('/hero_powers', methods=['GET'])
    def get_hero_powers():
        hero_powers = HeroPower.query.all()
        return jsonify([hp.serialize() for hp in hero_powers])

    return app

# Run directly
if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        db.create_all()
    app.run(debug=True)
