from app import create_app, db
from models import Hero, Power, HeroPower

def seed_data():
    app = create_app()
    with app.app_context():
        db.drop_all()  # start fresh
        db.create_all()

        # Heroes
        hero1 = Hero(name="Clark Kent", alias="Superman")
        hero2 = Hero(name="Bruce Wayne", alias="Batman")
        db.session.add_all([hero1, hero2])

        # Powers
        power1 = Power(name="Super Strength", description="Very strong")
        power2 = Power(name="Flight", description="Can fly")
        power3 = Power(name="Martial Arts", description="Master fighter")
        db.session.add_all([power1, power2, power3])

        db.session.commit()

        # Hero-Powers
        db.session.add(HeroPower(hero_id=hero1.id, power_id=power1.id))
        db.session.add(HeroPower(hero_id=hero1.id, power_id=power2.id))
        db.session.add(HeroPower(hero_id=hero2.id, power_id=power3.id))

        db.session.commit()
        print("Database seeded successfully!")

if __name__ == '__main__':
    seed_data()
