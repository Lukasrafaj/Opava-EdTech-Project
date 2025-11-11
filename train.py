from website import create_app, db
from website.models import User

app = create_app()

with app.app_context():
    print("All users in the database:\n")
    user = User.query.get(1)
    print(user.id)
    

user.is_authenticated