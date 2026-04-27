from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from database import db
from models import Shipment, ShipmentLog, Employee, User, Branch

staff_bp = Blueprint('staff', __name__)

@staff_bp.route('/staff/dashboard')
@login_required
def dashboard():
    """Branch staff dashboard."""
    if current_user.role != 'staff':
        return redirect(url_for('index'))
    
    # Get staff's branch
    emp = Employee.query.filter_by(user_id=current_user.id).first()
    if not emp:
        flash('Staff record not found', 'danger')
        return redirect(url_for('index'))
        
    branch = Branch.query.get(emp.branch_id)
    
    # Shipments created but not yet accepted OR shipments at this branch
    # For simplicity, let's show all shipments that could be managed by this branch
    shipments = Shipment.query.filter((Shipment.branch_id == branch.id) | (Shipment.branch_id == None)).all()
    
    # Get available couriers for this branch
    couriers = Employee.query.filter_by(branch_id=branch.id, employee_type='courier').all()
    courier_users = [User.query.get(c.user_id) for c in couriers]
    
    return render_template('dashboard/staff.html', shipments=shipments, branch=branch, couriers=courier_users)

@staff_bp.route('/staff/shipment/<int:id>/update', methods=['POST'])
@login_required
def update_status(id):
    """Update shipment status and assign branch if needed."""
    if current_user.role != 'staff':
        return redirect(url_for('index'))
        
    shipment = Shipment.query.get_or_404(id)
    status = request.form.get('status')
    courier_id = request.form.get('courier_id')
    
    emp = Employee.query.filter_by(user_id=current_user.id).first()
    
    shipment.status = status
    if not shipment.branch_id:
        shipment.branch_id = emp.branch_id
        
    if courier_id:
        shipment.courier_id = courier_id
        
    log = ShipmentLog(shipment_id=shipment.id, status=status, description=f'Status updated by staff {current_user.name}')
    db.session.add(log)
    db.session.commit()
    
    flash('Shipment updated successfully', 'success')
    return redirect(url_for('staff.dashboard'))
