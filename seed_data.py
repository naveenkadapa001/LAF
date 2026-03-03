import sqlite3
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta

def seed_database():
    """Populate the database with sample data for testing"""
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Check if data already exists
    cursor.execute('SELECT COUNT(*) FROM users')
    if cursor.fetchone()[0] > 0:
        print("Database already contains data. Skipping seed.")
        conn.close()
        return
    
    # Create admin user
    admin_password = generate_password_hash('admin123')
    cursor.execute('''
        INSERT INTO users (name, email, password, role)
        VALUES (?, ?, ?, ?)
    ''', ('Admin User', 'admin@svu.edu', admin_password, 'admin'))
    
    # Create regular users
    user_password = generate_password_hash('user123')
    users_data = [
        ('John Smith', 'john@svu.edu', user_password, 'user'),
        ('Sarah Johnson', 'sarah@svu.edu', user_password, 'user'),
        ('Mike Davis', 'mike@svu.edu', user_password, 'user'),
        ('Emily Brown', 'emily@svu.edu', user_password, 'user')
    ]
    
    cursor.executemany('''
        INSERT INTO users (name, email, password, role)
        VALUES (?, ?, ?, ?)
    ''', users_data)
    
    # Create sample items
    items_data = [
        (2, 'Black iPhone 13', 'Lost black iPhone 13 near the library entrance', None, 
         '2024-10-10', 'Main Library', 'electronics', 'lost'),
        (3, 'Student ID Card', 'Found student ID card in cafeteria', None,
         '2024-10-11', 'Student Cafeteria', 'id_cards', 'found'),
        (2, 'Blue Backpack', 'Lost blue Nike backpack with laptop inside', None,
         '2024-10-09', 'Science Building', 'accessories', 'lost'),
        (4, 'Calculus Textbook', 'Found calculus textbook in classroom B12', None,
         '2024-10-12', 'Building B - Room 12', 'books', 'found'),
        (5, 'Black Wallet', 'Lost black leather wallet near parking lot', None,
         '2024-10-11', 'Parking Lot A', 'accessories', 'lost'),
        (3, 'AirPods Pro', 'Found white AirPods Pro in gym locker room', None,
         '2024-10-13', 'Sports Complex', 'electronics', 'found')
    ]
    
    cursor.executemany('''
        INSERT INTO items (user_id, name, description, image, date, location, category, type)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', items_data)
    
    # Create sample claims
    claims_data = [
        (1, 3, 'pending', 'This is my iPhone, I can provide the IMEI number to verify.'),
        (2, 4, 'approved', 'This is my student ID, thank you for finding it!'),
        (3, 5, 'pending', 'This is my backpack. It has my name tag inside.'),
        (6, 2, 'rejected', 'I think this might be mine.'),
        (5, 4, 'pending', 'I left my wallet in that area. It has my driver license.')
    ]
    
    cursor.executemany('''
        INSERT INTO claims (item_id, user_id, status, message)
        VALUES (?, ?, ?, ?)
    ''', claims_data)
    
    conn.commit()
    conn.close()
    print("✅ Database seeded successfully with sample data!")
    print("\nTest Accounts:")
    print("Admin: admin@svu.edu / admin123")
    print("User: john@svu.edu / user123")
    print("User: sarah@svu.edu / user123")

if __name__ == '__main__':
    seed_database()
