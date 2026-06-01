from flask import Blueprint, render_template
from app.models import Semestre, Acquisition

# C'est cette ligne qui manque ou qui a une faute de frappe !
comp_bp = Blueprint('competences', __name__)

@comp_bp.route('/recap')
def recap_competences():
    # Ton code pour afficher les compétences
    return render_template('recap.py') # ou le nom de ton template