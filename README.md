# Cargo Tracking and Delivery Management System

## Project Purpose
A comprehensive web-based solution for managing cargo shipments, tracking delivery statuses, and administrative oversight of branches and employees. This project is designed to demonstrate software engineering principles including role-based access control, database relationships, and professional UI/UX design.

## System Actors
1. **Customer**: Can register, create shipments, track their packages, and view history.
2. **Branch Staff**: Accepts incoming shipments, updates statuses, and assigns couriers.
3. **Courier**: Manages assigned deliveries and reports delivery outcomes.
4. **Admin**: Manages users, branches, and employee assignments.

## Features
- **Real-time Tracking**: Dynamic tracking page with shipment history.
- **Role-based Dashboards**: Custom interfaces for each user type.
- **Auto-generated Tracking**: Unique 10-character alphanumeric tracking IDs.
- **Fee Calculation**: Automated shipping cost estimation based on package weight.
- **Status Management**: Complete lifecycle tracking from 'Created' to 'Delivered'.
- **Responsive Design**: Modern Bootstrap 5 interface optimized for all devices.

## Database Tables
- `users`: Authentication and role details.
- `branches`: Distribution center information.
- `shipments`: Core shipment data (sender, receiver, weight, fee, status).
- `shipment_logs`: Audit trail for every status change.
- `employees`: Linking users to specific branches as staff or couriers.

## How to Run
1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Seed Database**:
   ```bash
   python seed.py
   ```
3. **Start Application**:
   ```bash
   python app.py
   ```
4. **Access URL**: `http://127.0.0.1:5000`

## Sample Users
- **Admin**: `admin@cargo.com` / `admin123`
- **Branch Staff**: `staff@cargo.com` / `staff123`
- **Courier**: `courier@cargo.com` / `courier123`
- **Customer**: `customer@cargo.com` / `customer123`

## UML Diagram Relation
- `User` has a **1-to-Many** relationship with `Shipment` (as a customer).
- `Branch` has a **1-to-Many** relationship with `Employee`.
- `Shipment` has a **1-to-Many** relationship with `ShipmentLog`.
- `Employee` links `User` and `Branch` in a **Many-to-1** relationship.

---
*Developed as a Software Engineering Project.*
