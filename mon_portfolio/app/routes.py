from flask import Blueprint, render_template, request, redirect, url_for, current_app
from app.models import Competence, db

# On définit le blueprint que tu as enregistré dans __init__.py
main = Blueprint('main', __name__)

@main.route('/')
def profile():
    # 1. Infos étudiant depuis le fichier de config (Consigne 1)
    # Assure-toi d'avoir STUDENT_INFO dans ton fichier config.py
    infos = current_app.config.get('STUDENT_INFO', {
        'nom': 'Mugenzi', 
        'prenom': 'Galilee', 
        'formation': 'BUT R&T',
        'bio': 'Étudiant passionné.'
    })
    
    # 2. Récapitulatif des compétences (Consigne 2)
    toutes_les_comp = Competence.query.all()
    
    return render_template('profile.html', profile=infos, competences=toutes_les_comp)

@main.route('/valider', methods=['GET', 'POST'])
def valider_competence():
    # 3. Formulaire de validation des niveaux (Consigne 3)
    toutes_les_comp = Competence.query.all()
    
    if request.method == 'POST':
        comp_id = request.form.get('comp_id')
        nouveau_niveau = request.form.get('niveau')
        
        comp = Competence.query.get(comp_id)
        if comp:
            comp.niveau = nouveau_niveau
            db.session.commit()
            return redirect(url_for('main.profile'))
            
    return render_template('valider_competence.html', toutes_les_competences=toutes_les_comp)