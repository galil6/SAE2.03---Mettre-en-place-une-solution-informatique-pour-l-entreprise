import os 

# 1. Tu DOIS définir la classe de base d'abord
class Config:
    SECRET_KEY = "ma_cle_secrete"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

PROFILE = {

    "nom": "Mugenzi",

    "prenom": "Galilee",

    "etablissement": "IUT de Bethune",

    "formation": "BUT Réseaux et Télécoms",

    "email": "galilee_mugenzikayumba@univ-artois.fr",

    "bio": "Étudiant passionné par le déploiement d'infrastructures.À la recherche d'une alternance"

}

# 2. ENSUITE tu peux hériter de Config
class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://admin:password@localhost/portfolio_db"

class DockerConfig(Config):
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:root_password@db/portfolio_db"

# 3. Et enfin le dictionnaire de mapping
config = {
    'default': DevelopmentConfig,
    'development': DevelopmentConfig,
    'docker': DockerConfig
}