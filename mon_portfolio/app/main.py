# app/routes/main.py

from flask import Blueprint, render_template
from app.models import Semestre, Acquisition, NIVEAUX
from config import PROFILE

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return render_template("profile.html", profile=PROFILE)


@main_bp.route("/competences-recap")
def recap():
    semestres = Semestre.query.order_by(Semestre.code).all()

    # Statistiques globales
    total = Acquisition.query.count()
    acquis = Acquisition.query.filter(
        Acquisition.niveau.in_(["acquis", "expert"])
    ).count()
    en_cours = Acquisition.query.filter(
        Acquisition.niveau == "en_cours"
    ).count()
    presque = Acquisition.query.filter(
        Acquisition.niveau == "presque_acquis"
    ).count()

    stats = {
        "total": total,
        "acquis": acquis,
        "en_cours": en_cours,
        "presque": presque,
        "non_acquis": total - acquis - en_cours - presque,
        "pct_acquis": round(acquis / total * 100) if total else 0,
    }

    return render_template("recap.html", semestres=semestres, stats=stats, niveaux=NIVEAUX)
