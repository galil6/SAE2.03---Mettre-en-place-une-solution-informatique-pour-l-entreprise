# Utiliser une image de base Python légère
FROM python:3.10-slim

# Définir le dossier de travail dans le conteneur
WORKDIR /app

# Installer les dépendances système nécessaires pour MySQL et la compilation
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    default-libmysqlclient-dev \
    pkg-config \
    && rm -rf /var/lib/apt/lists/*

# Copier et installer les dépendances Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copier l'intégralité du code source de l'application
COPY . .

# Exposer le port de Flask
EXPOSE 5000

# Commande pour lancer l'application (ajustez 'run.py' selon votre script de lancement)
CMD ["python", "run.py"]