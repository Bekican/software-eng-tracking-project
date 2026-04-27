from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from database import db
from models import User, Branch, Employee, Shipment

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/admin/dashboard')
@login_required
def dashboard():
    """Admin dashboard overview."""
    if current_user.role != 'admin':
        return redirect(url_for('index'))
    
    user_count = User.query.count()
    shipment_count = Shipment.query.count()
    branch_count = Branch.query.count()
    
    return render_template('dashboard/admin.html', 
                           user_count=user_count, 
                           shipment_count=shipment_count, 
                           branch_count=branch_count)

@admin_bp.route('/admin/branches', methods=['GET', 'POST'])
@login_required
def manage_branches():
    """Manage cargo branches."""
    if current_user.role != 'admin':
        return redirect(url_for('index'))
        
    if request.method == 'POST':
        name = request.form.get('name')
        address = request.form.get('address')
        new_branch = Branch(branch_name=name, address=address)
        db.session.add(new_branch)
        db.session.commit()
        flash('Branch added', 'success')
        
    branches = Branch.query.all()
    return render_template('dashboard/admin_branches.html', branches=branches)

@admin_bp.route('/admin/employees', methods=['GET', 'POST'])
@login_required
def manage_employees():
    """Manage staff and couriers."""
    if current_user.role != 'admin':
        return redirect(url_for('index'))
        
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role') # staff or courier
        branch_id = request.form.get('branch_id')
        
        user = User(name=name, email=email, role=role)
        user.set_password(password)
        db.session.add(user)
        db.session.flush()
        
        emp = Employee(user_id=user.id, branch_id=branch_id, employee_type=role)
        db.session.add(emp)
        db.session.commit()
        flash('Employee added', 'success')
        
    branches = Branch.query.all()
    employees = db.session.query(User, Employee, Branch).join(Employee, User.id == Employee.user_id).join(Branch, Employee.branch_id == Branch.id).all()
    
    return render_template('dashboard/admin_employees.html', branches=branches, employees=employees)

@admin_bp.route('/admin/users')
@login_required
def list_users():
    """List all system users."""
    if current_user.role != 'admin':
        return redirect(url_for('index'))
    users = User.query.all()
    return render_template('dashboard/admin_users.html', users=users)
