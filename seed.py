from app import create_app
from database import db
from models import User, Branch, Employee

def seed_data():
    app = create_app()
    with app.app_context():
        # Create tables
        db.create_all()
        
        # Check if already seeded
        if User.query.filter_by(email='admin@cargo.com').first():
            print("Database already seeded.")
            return

        # 1. Create Admin
        admin = User(name='System Admin', email='admin@cargo.com', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)

        # 2. Create Branches
        b1 = Branch(branch_name='Istanbul Central', address='Levent, Istanbul')
        b2 = Branch(branch_name='Ankara Hub', address='Kizilay, Ankara')
        db.session.add_all([b1, b2])
        db.session.flush()

        # 3. Create Staff
        staff = User(name='Branch Staff 1', email='staff@cargo.com', role='staff')
        staff.set_password('staff123')
        db.session.add(staff)
        db.session.flush()
        
        emp_staff = Employee(user_id=staff.id, branch_id=b1.id, employee_type='staff')
        db.session.add(emp_staff)

        # 4. Create Courier
        courier = User(name='John Courier', email='courier@cargo.com', role='courier')
        courier.set_password('courier123')
        db.session.add(courier)
        db.session.flush()
        
        emp_courier = Employee(user_id=courier.id, branch_id=b1.id, employee_type='courier')
        db.session.add(emp_courier)

        # 5. Create Customer
        customer = User(name='Alice Customer', email='customer@cargo.com', role='customer')
        customer.set_password('customer123')
        db.session.add(customer)

        db.session.commit()
        print("Database seeded successfully!")

if __name__ == '__main__':
    seed_data()
