from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from database import db
from models import Shipment, ShipmentLog

courier_bp = Blueprint('courier', __name__)

@courier_bp.route('/courier/dashboard')
@login_required
def dashboard():
    """Courier dashboard showing assigned shipments."""
    if current_user.role != 'courier':
        return redirect(url_for('index'))
    
    shipments = Shipment.query.filter_by(courier_id=current_user.id).all()
    return render_template('dashboard/courier.html', shipments=shipments)

@courier_bp.route('/courier/shipment/<int:id>/update', methods=['POST'])
@login_required
def update_delivery(id):
    """Update shipment delivery status."""
    if current_user.role != 'courier':
        return redirect(url_for('index'))
        
    shipment = Shipment.query.get_or_404(id)
    if shipment.courier_id != current_user.id:
        flash('Unauthorized', 'danger')
        return redirect(url_for('courier.dashboard'))
        
    status = request.form.get('status')
    description = request.form.get('description')
    
    shipment.status = status
    log = ShipmentLog(shipment_id=shipment.id, status=status, description=description)
    db.session.add(log)
    db.session.commit()
    
    flash('Shipment updated', 'success')
    return redirect(url_for('courier.dashboard'))
