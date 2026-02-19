from flask import Flask, render_template, redirect, url_for, flash, request, abort
from flask_login import login_user, logout_user, login_required, current_user
from config import Config
from extensions import db, login_manager
from models import User, Asset
from forms import LoginForm, AssetForm
from werkzeug.utils import secure_filename
import os
import uuid
from sqlalchemy import func
from datetime import datetime

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize Extensions
    db.init_app(app)
    login_manager.init_app(app)

    # Create upload folder if not exists
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])

    return app

app = create_app()

@app.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            next_page = request.args.get('next')
            flash('Logged in successfully.', 'success')
            return redirect(next_page) if next_page else redirect(url_for('dashboard'))
        else:
            flash('Login Unsuccessful. Please check username and password', 'danger')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    total_assets = Asset.query.count()
    total_value = db.session.query(func.sum(Asset.cost)).scalar() or 0
    
    # Calculate current fiscal year purchase total (assuming FY starts Jan 1st for simplicity, or adjust as needed)
    # Let's assume fiscal year matches calendar year for now unless specified otherwise.
    current_year = datetime.now().year
    fy_start = datetime(current_year, 1, 1)
    fy_end = datetime(current_year, 12, 31)
    
    fy_total = db.session.query(func.sum(Asset.cost)).filter(Asset.purchase_date.between(fy_start, fy_end)).scalar() or 0
    
    return render_template('dashboard.html', total_assets=total_assets, total_value=total_value, fy_total=fy_total)

@app.route('/assets')
@login_required
def list_assets():
    assets = Asset.query.order_by(Asset.purchase_date.desc()).all()
    return render_template('asset_list.html', assets=assets)

@app.route('/assets/add', methods=['GET', 'POST'])
@login_required
def add_asset():
    form = AssetForm()
    if form.validate_on_submit():
        filename = None
        if form.photo.data:
            file = form.photo.data
            # Generate unique filename
            filename = secure_filename(file.filename)
            unique_filename = f"{uuid.uuid4().hex}_{filename}"
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_filename))
            filename = unique_filename
        
        asset = Asset(
            asset_id=form.asset_id.data,
            description=form.description.data,
            purchase_date=form.purchase_date.data,
            cost=form.cost.data,
            purchased_from=form.purchased_from.data,
            model=form.model.data,
            brand=form.brand.data,
            serial_number=form.serial_number.data,
            site=form.site.data,
            location=form.location.data,
            category=form.category.data,
            department=form.department.data,
            photo=filename
        )
        db.session.add(asset)
        db.session.commit()
        flash('Asset has been created!', 'success')
        return redirect(url_for('list_assets'))
    return render_template('asset_form.html', form=form, title='Add Asset')

@app.route('/assets/<int:asset_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_asset(asset_id):
    asset = Asset.query.get_or_404(asset_id)
    # Check permissions if strict role based (Admin/User both can edit but maybe limit Standard User in future? Requirement says Standard can edit)
    
    form = AssetForm()
    if form.validate_on_submit():
        if form.photo.data:
            # Delete old photo if exists? Optional.
            file = form.photo.data
            filename = secure_filename(file.filename)
            unique_filename = f"{uuid.uuid4().hex}_{filename}"
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], unique_filename))
            asset.photo = unique_filename
        
        asset.asset_id = form.asset_id.data
        asset.description = form.description.data
        asset.purchase_date = form.purchase_date.data
        asset.cost = form.cost.data
        asset.purchased_from = form.purchased_from.data
        asset.model = form.model.data
        asset.brand = form.brand.data
        asset.serial_number = form.serial_number.data
        asset.site = form.site.data
        asset.location = form.location.data
        asset.category = form.category.data
        asset.department = form.department.data
        
        db.session.commit()
        flash('Asset has been updated!', 'success')
        return redirect(url_for('list_assets'))
    elif request.method == 'GET':
        form.asset_id.data = asset.asset_id
        form.description.data = asset.description
        form.purchase_date.data = asset.purchase_date
        form.cost.data = asset.cost
        form.purchased_from.data = asset.purchased_from
        form.model.data = asset.model
        form.brand.data = asset.brand
        form.serial_number.data = asset.serial_number
        form.site.data = asset.site
        form.location.data = asset.location
        form.category.data = asset.category
        form.department.data = asset.department
        
    return render_template('asset_form.html', form=form, title='Edit Asset')

@app.route('/assets/<int:asset_id>/delete', methods=['POST'])
@login_required
def delete_asset(asset_id):
    asset = Asset.query.get_or_404(asset_id)
    db.session.delete(asset)
    db.session.commit()
    flash('Asset has been deleted.', 'success')
    return redirect(url_for('list_assets'))

@app.route('/search')
@login_required
def search_assets():
    query = request.args.get('q')
    if query:
        assets = Asset.query.filter(
            (Asset.description.ilike(f'%{query}%')) | 
            (Asset.asset_id.ilike(f'%{query}%')) |
            (Asset.serial_number.ilike(f'%{query}%')) |
            (Asset.brand.ilike(f'%{query}%'))
        ).all()
    else:
        assets = []
    return render_template('asset_list.html', assets=assets, title='Search Results')

if __name__ == '__main__':
    app.run(debug=True)
