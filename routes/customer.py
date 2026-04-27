import random
import string
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from database import db
from models import Shipment, ShipmentLog

customer_bp = Blueprint('customer', __name__)

def generate_tracking_number():
    """Generate a unique 10-character tracking number."""
    return 'CG' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

@customer_bp.route('/customer/dashboard')
@login_required
def dashboard():
    """Customer dashboard showing their shipments."""
    if current_user.role != 'customer':
        return redirect(url_for('index'))
    shipments = Shipment.query.filter_by(customer_id=current_user.id).order_by(Shipment.created_at.desc()).all()
    return render_template('dashboard/customer.html', shipments=shipments)

@customer_bp.route('/customer/shipment/create', methods=['GET', 'POST'])
@login_required
def create_shipment():
    """Form to create a new shipment."""
    if current_user.role != 'customer':
        return redirect(url_for('index'))
        
    if request.method == 'POST':
        sender_name = request.form.get('sender_name')
        receiver_name = request.form.get('receiver_name')
        receiver_address = request.form.get('receiver_address')
        receiver_phone = request.form.get('receiver_phone')
        weight = float(request.form.get('weight'))
        
        # Calculate fee: base 20 + 5 per kg
        fee = 20.0 + (weight * 5.0)
        
        tracking_number = generate_tracking_number()
        
        new_shipment = Shipment(
            tracking_number=tracking_number,
            sender_name=sender_name,
            receiver_name=receiver_name,
            receiver_address=receiver_address,
            receiver_phone=receiver_phone,
            weight=weight,
            fee=fee,
            customer_id=current_user.id,
            status='Created'
        )
        
        db.session.add(new_shipment)
        db.session.flush() # To get the shipment ID
        
        # Log the initial status
        log = ShipmentLog(shipment_id=new_shipment.id, status='Created', description='Shipment created by customer')
        db.session.add(log)
        db.session.commit()
        
        flash(f'Shipment created! Tracking Number: {tracking_number}', 'success')
        return redirect(url_for('customer.dashboard'))
        
    return render_template('dashboard/customer_create.html')

@customer_bp.route('/track', methods=['GET', 'POST'])
def track():
    """Track a shipment by tracking number."""
    shipment = None
    logs = []
    if request.method == 'POST':
        tracking_number = request.form.get('tracking_number')
        shipment = Shipment.query.filter_by(tracking_number=tracking_number).first()
        if shipment:
            logs = ShipmentLog.query.filter_by(shipment_id=shipment.id).order_by(ShipmentLog.created_at.desc()).all()
        else:
            flash('Shipment not found', 'warning')
            
    return render_template('track.html', shipment=shipment, logs=logs)
