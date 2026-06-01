# app/models.py

from app import db, login_manager
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash


# -------------------------------------------------------
# Modèles de compétences
# -------------------------------------------------------

class Semestre(db.Model):
    __tablename__ = "semestre"
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), nullable=False, unique=True)
    nom = db.Column(db.String(100), nullable=False)

    blocs = db.relationship("Bloc", backref="semestre", lazy=True, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Semestre {self.code}>"


class Bloc(db.Model):
    __tablename__ = "bloc"
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), nullable=False, unique=True)
    nom = db.Column(db.String(200), nullable=False)
    semestre_id = db.Column(db.Integer, db.ForeignKey("semestre.id"), nullable=False)

    competences = db.relationship("Competence", backref="bloc", lazy=True, cascade="all, delete-orphan")
    def __repr__(self):
        return f"<Bloc {self.code}>"


class Competence(db.Model):
    __tablename__ = 'competence' # Optionnel mais aide à clarifier
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(10), nullable=False)
    nom = db.Column(db.String(100), nullable=False)
    niveau = db.Column(db.String(50), default='non acquis')
    bloc_id = db.Column(db.Integer, db.ForeignKey('bloc.id'), nullable=False)

    def __init__(self, nom, bloc_id, code, niveau='non acquis'):
        self.nom = nom
        self.code = code
        self.niveau = niveau
        self.bloc_id = bloc_id
    def __repr__(self):
        return f"<Competence {self.code}>"

NIVEAUX = {
    "non_acquis":     ("Non acquis",        "danger",   0),
    "en_cours":       ("En cours",           "warning",  25),
    "presque_acquis": ("Presque acquis",     "info",     60),
    "acquis":         ("Acquis",             "success",  85),
    "expert":         ("Expert",             "primary",  100),
}


class Acquisition(db.Model):
    __tablename__ = "acquisition"
    id = db.Column(db.Integer, primary_key=True)
    competence_id = db.Column(db.Integer, db.ForeignKey("competence.id"), nullable=False, unique=True)
    niveau = db.Column(
        db.Enum("non_acquis", "en_cours", "presque_acquis", "acquis", "expert"),
        nullable=False,
        default="non_acquis",
    )
    date_maj = db.Column(db.DateTime, server_default=db.func.now(), onupdate=db.func.now())
    # À ajouter à la fin de votre classe Acquisition dans app/models.py :
    def __init__(self, competence_id, niveau="non_acquis"):
        self.competence_id = competence_id
        self.niveau = niveau
    @property
    def label(self):
        return NIVEAUX.get(self.niveau, ("Inconnu", "secondary", 0))[0]

    @property
    def badge_class(self):
        return NIVEAUX.get(self.niveau, ("Inconnu", "secondary", 0))[1]

    @property
    def progress(self):
        return NIVEAUX.get(self.niveau, ("Inconnu", "secondary", 0))[2]

    def __repr__(self):
        return f"<Acquisition comp={self.competence_id} niveau={self.niveau}>"


# -------------------------------------------------------
# Modèle utilisateur
# -------------------------------------------------------

class Utilisateur(UserMixin, db.Model):
    __tablename__ = "utilisateur"
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), nullable=False, unique=True)
    password_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f"<Utilisateur {self.username}>"


@login_manager.user_loader
def load_user(user_id):
    return Utilisateur.query.get(int(user_id))