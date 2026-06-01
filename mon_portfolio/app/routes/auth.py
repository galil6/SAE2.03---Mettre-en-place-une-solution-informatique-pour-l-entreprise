from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required

# On définit le blueprint
auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    # Import local pour éviter les erreurs d'import circulaire
    from app.models import Utilisateur 

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # 1. On cherche l'utilisateur dans la base MySQL
        user = Utilisateur.query.filter_by(username=username).first()
        
        # 2. Vérification sécurisée avec ta méthode check_password
        if user and user.check_password(password):
            login_user(user)
            
            # Redirection intelligente (vers la page demandée ou vers valider)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('main.valider'))
        else:
            flash('Identifiants incorrects. Veuillez réessayer.')
            return redirect(url_for('auth.login'))
            
    return render_template('login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('main.index'))