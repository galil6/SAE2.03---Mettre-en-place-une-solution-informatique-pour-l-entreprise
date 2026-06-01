from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from app.models import db, Competence, Semestre, Acquisition, NIVEAUX, Bloc
from config import PROFILE

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    all_competences = Competence.query.all()
    return render_template("profile.html", profile=PROFILE, competences=all_competences)

@main_bp.route("/competences-recap")
def recap():
    semestres = Semestre.query.order_by(Semestre.code).all()

    # Statistiques globales
    total = Acquisition.query.count()
    acquis = Acquisition.query.filter(Acquisition.niveau.in_(["acquis", "expert"])).count()
    en_cours = Acquisition.query.filter(Acquisition.niveau == "en_cours").count()
    presque = Acquisition.query.filter(Acquisition.niveau == "presque_acquis").count()

    stats = {
        "total": total,
        "acquis": acquis,
        "en_cours": en_cours,
        "presque": presque,
        "non_acquis": total - acquis - en_cours - presque,
        "pct_acquis": round(acquis / total * 100) if total else 0,
    }

    return render_template("recap.html", semestres=semestres, stats=stats, niveaux=NIVEAUX)

@main_bp.route('/supprimer-competence/<int:id>')
@login_required  # CRUCIAL : Protéger la suppression !
def supprimer_competence(id):
    comp = Competence.query.get_or_404(id)
    db.session.delete(comp)
    db.session.commit()
    return redirect(url_for('main.valider'))

@main_bp.route('/valider', methods=['GET', 'POST'])
@login_required
def valider():
    if request.method == 'POST':
        # --- CAS 1 : MISE À JOUR D'UNE COMPÉTENCE EXISTANTE (Formulaire du haut) ---
        if 'comp_id' in request.form:
            comp_id = request.form.get('comp_id')
            niveau_choisi = request.form.get('niveau')
            
            # On cherche l'acquisition existante ou on la crée
            acq = Acquisition.query.filter_by(competence_id=comp_id).first()
            if acq:
                acq.niveau = niveau_choisi
            else:
                acq = Acquisition(competence_id=comp_id, niveau=niveau_choisi)
                db.session.add(acq)
            
            # Optionnel : Mettre aussi à jour le champ niveau de Competence si vous l'avez gardé
            comp = Competence.query.get(comp_id)
            if comp:
                comp.niveau = niveau_choisi
                
            db.session.commit()
            return redirect(url_for('main.valider'))

        # --- CAS 2 : AJOUT D'UNE NOUVELLE COMPÉTENCE (Formulaire du bas) ---
        elif 'code' in request.form:
            nouveau_nom = request.form.get('nom')
            nouveau_code = request.form.get('code')
            bloc_choisi_id = request.form.get('bloc_id')
            niveau_initial = request.form.get('niveau')

            if nouveau_nom and nouveau_code and bloc_choisi_id:
                # Création de la compétence
                nouvelle_c = Competence(
                    nom=nouveau_nom, 
                    code=nouveau_code, 
                    bloc_id=int(bloc_choisi_id),
                    niveau=niveau_initial # au cas où votre modèle l'utilise encore
                )
                db.session.add(nouvelle_c)
                db.session.flush() # Génère l'ID immédiatement

                # Création de son historique d'acquisition lié
                nouvelle_acq = Acquisition(
                    competence_id=nouvelle_c.id,
                    niveau=niveau_initial
                )
                db.session.add(nouvelle_acq)
                
                db.session.commit()
                return redirect(url_for('main.valider'))

    # --- AFFICHAGE DE LA PAGE (GET) ---
    competences = Competence.query.all()
    # ATTENTION : On récupère bien les Blocs ici pour le menu déroulant parent !
    blocs = Bloc.query.all() 
    return render_template('valider_competence.html', competences=competences, blocs=blocs, niveaux=NIVEAUX)