from app import create_app, db
from app.models import Utilisateur

app = create_app(config_name="development")

with app.app_context():
    # 1. On vérifie si l'utilisateur existe déjà pour éviter le plantage
    user_test = Utilisateur.query.filter_by(username="admin").first()
    
    if not user_test:
        # 2. Création propre
        nouveau_user = Utilisateur()
        nouveau_user.username = "admin"
        nouveau_user.set_password("admin123") # Utilise ta méthode de image_48e084.png
        
        db.session.add(nouveau_user)
        db.session.commit()
        print("✅ Succès : Utilisateur 'admin' créé (MDP: admin123)")
    else:
        print("ℹ️ L'utilisateur 'admin' existe déjà dans la base.")