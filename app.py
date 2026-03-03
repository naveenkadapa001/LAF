import os
import sqlite3
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from flask import Flask, render_template, request, redirect, url_for, flash, session, send_from_directory
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_wtf.csrf import CSRFProtect
from functools import wraps
from init_db import init_database
import secrets
from datetime import timedelta
app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SESSION_SECRET', 'dev-secret-key-change-in-production')
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

# Initialize extensions
csrf = CSRFProtect(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# User class for Flask-Login
class User(UserMixin):
    def __init__(self, id, name, email, role):
        self.id = id
        self.name = name
        self.email = email
        self.role = role

@login_manager.user_loader
def load_user(user_id):
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    conn.close()
    if user:
        return User(user[0], user[1], user[2], user[4])
    return None

# Database helper function
def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

def migrate_db():
    conn = get_db()
    cursor = conn.cursor()
    try:
        # Check if the column already exists
        cursor.execute("PRAGMA table_info(claims)")
        columns = [row[1] for row in cursor.fetchall()]
        if 'collection_location' not in columns:
            cursor.execute('ALTER TABLE claims ADD COLUMN collection_location TEXT')
            conn.commit()
            print("Database migrated successfully: added 'collection_location' to 'claims' table.")
        if 'proof_image' not in columns:
            cursor.execute('ALTER TABLE claims ADD COLUMN proof_image TEXT')
            conn.commit()
            print("Database migrated successfully: added 'proof_image' to 'claims' table.")
        if 'proof_description' not in columns:
            cursor.execute('ALTER TABLE claims ADD COLUMN proof_description TEXT')
            conn.commit()
            print("Database migrated successfully: added 'proof_description' to 'claims' table.")

        # Check if password_reset_tokens table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='password_reset_tokens'")
        if cursor.fetchone() is None:
            cursor.execute('''
                CREATE TABLE password_reset_tokens (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    token TEXT UNIQUE NOT NULL,
                    expires_at TIMESTAMP NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            ''')
            conn.commit()
            print("Database migrated successfully: created 'password_reset_tokens' table.")

        # Check if item_images table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='item_images'")
        if cursor.fetchone() is None:
            cursor.execute('''
                CREATE TABLE item_images (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    item_id INTEGER NOT NULL,
                    filename TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (item_id) REFERENCES items(id) ON DELETE CASCADE
                )
            ''')
            conn.commit()
            print("Database migrated successfully: created 'item_images' table.")



    except Exception as e:

        print(f"Error during migration: {e}")

    finally:

        conn.close()



# Admin required decorator

def admin_required(f):

    @wraps(f)

    def decorated_function(*args, **kwargs):

        if not current_user.is_authenticated or current_user.role != 'admin':

            flash('Access denied. Admin privileges required.', 'danger')

            return redirect(url_for('index'))

        return f(*args, **kwargs)

    return decorated_function



def user_only(f):

    @wraps(f)

    def decorated_function(*args, **kwargs):

        if current_user.is_authenticated and current_user.role == 'admin':

            flash('Admins do not have access to this page.', 'danger')

            return redirect(url_for('admin_dashboard'))

        return f(*args, **kwargs)

    return decorated_function



# File upload helper

def allowed_file(filename):

    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS



# File upload helper

def allowed_file(filename):

    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS



def create_notification(user_id, message):

    conn = get_db()

    conn.execute('INSERT INTO notifications (user_id, message) VALUES (?, ?)', (user_id, message))

    conn.commit()

    conn.close()



@app.context_processor

def inject_notifications():

    if current_user.is_authenticated:

        conn = get_db()

        notifications = conn.execute('SELECT * FROM notifications WHERE user_id = ? AND is_read = 0 ORDER BY created_at DESC', (current_user.id,)).fetchall()

        conn.close()

        return dict(notifications=notifications)

    return dict(notifications=None)



# Route to serve uploaded files

@app.route('/uploads/<path:filename>')

def uploaded_file(filename):

    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)



# Routes

@app.route('/')

def index():

    conn = get_db()

    items = conn.execute('''

        SELECT items.*, users.name as user_name, MIN(item_images.filename) as image

        FROM items 

        JOIN users ON items.user_id = users.id 

        LEFT JOIN item_images ON items.id = item_images.item_id

        WHERE items.status = 'active'

        GROUP BY items.id

        ORDER BY items.created_at DESC 

        LIMIT 6

    ''').fetchall()

    conn.close()

    return render_template('index.html', items=items)



@app.route('/register', methods=['GET', 'POST'])

def register():

    if request.method == 'POST':

        name = request.form.get('name')

        email = request.form.get('email')

        password = request.form.get('password')

        

        if not name or not email or not password:

            flash('All fields are required!', 'danger')

            return redirect(url_for('register'))

        

        conn = get_db()

        existing_user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()

        

        if existing_user:

            flash('Email already registered!', 'danger')

            conn.close()

            return redirect(url_for('register'))

        

        hashed_password = generate_password_hash(password)

        cursor = conn.cursor()

        cursor.execute('INSERT INTO users (name, email, password) VALUES (?, ?, ?)',

                    (name, email, hashed_password))

        user_id = cursor.lastrowid

        conn.commit()

        create_notification(user_id, 'Welcome to the portal!')

        conn.close()

        

        flash('Registration successful! Please login.', 'success')

        return redirect(url_for('login'))

    

    return render_template('register.html')



@app.route('/login', methods=['GET', 'POST'])

def login():

    if request.method == 'POST':

        email = request.form.get('email')

        password = request.form.get('password')

        

        conn = get_db()

        user = conn.execute('SELECT * FROM users WHERE email = ? AND active = 1', (email,)).fetchone()

        conn.close()

        

        if user and password and check_password_hash(user[3], password):

            user_obj = User(user[0], user[1], user[2], user[4])

            login_user(user_obj)

            flash(f'Welcome back, {user[1]}!', 'success')

            return redirect(url_for('index'))

        else:

            flash('Invalid email or password!', 'danger')

    

    return render_template('login.html')



@app.route('/logout')

@login_required

def logout():

    logout_user()

    flash('You have been logged out.', 'info')

    return redirect(url_for('index'))



@app.route('/forgot_password', methods=['GET', 'POST'])

def forgot_password():

    if request.method == 'POST':

        email = request.form.get('email')

        conn = get_db()

        user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()

        conn.close()



        if user:

            token = secrets.token_urlsafe(32)

            expires_at = datetime.now() + timedelta(hours=1)



            conn = get_db()

            conn.execute('INSERT INTO password_reset_tokens (user_id, token, expires_at) VALUES (?, ?, ?)',

                         (user['id'], token, expires_at))

            conn.commit()

            conn.close()



            reset_link = url_for('reset_password', token=token, _external=True)

            flash(f'Password reset link: {reset_link}', 'info')



        else:

            flash('Email address not found.', 'danger')



        return redirect(url_for('forgot_password'))



    return render_template('forgot_password.html')



@app.route('/reset_password/<token>', methods=['GET', 'POST'])

def reset_password(token):

    conn = get_db()

    reset_request = conn.execute('SELECT * FROM password_reset_tokens WHERE token = ?', (token,)).fetchone()

    conn.close()



    try:

        expires_at = datetime.strptime(reset_request['expires_at'], '%Y-%m-%d %H:%M:%S.%f')

    except ValueError:

        expires_at = datetime.strptime(reset_request['expires_at'], '%Y-%m-%d %H:%M:%S')



    if not reset_request or expires_at < datetime.now():

        flash('Invalid or expired password reset token.', 'danger')

        return redirect(url_for('forgot_password'))



    if request.method == 'POST':

        password = request.form.get('password')

        confirm_password = request.form.get('confirm_password')



        if password != confirm_password:

            flash('Passwords do not match.', 'danger')

            return redirect(url_for('reset_password', token=token))



        hashed_password = generate_password_hash(password)

        conn = get_db()

        conn.execute('UPDATE users SET password = ? WHERE id = ?', (hashed_password, reset_request['user_id']))

        conn.execute('DELETE FROM password_reset_tokens WHERE token = ?', (token,))

        conn.commit()

        conn.close()



        flash('Your password has been reset successfully.', 'success')

        return redirect(url_for('login'))



    return render_template('reset_password.html', token=token)



@app.route('/change_password', methods=['POST'])

@login_required

def change_password():

    current_password = request.form.get('current_password')

    new_password = request.form.get('new_password')

    confirm_password = request.form.get('confirm_password')



    conn = get_db()

    user = conn.execute('SELECT * FROM users WHERE id = ?', (current_user.id,)).fetchone()



    if not user or not check_password_hash(user['password'], current_password):

        flash('Invalid current password!', 'danger')

        conn.close()

        return redirect(url_for('profile'))



    if new_password != confirm_password:

        flash('New passwords do not match!', 'danger')

        conn.close()

        return redirect(url_for('profile'))



    hashed_password = generate_password_hash(new_password)

    conn.execute('UPDATE users SET password = ? WHERE id = ?', (hashed_password, current_user.id))

    conn.commit()

    conn.close()



    flash('Password changed successfully!', 'success')

    return redirect(url_for('profile'))



@app.route('/profile', methods=['GET', 'POST'])

@login_required

def profile():

    if request.method == 'POST':

        name = request.form.get('name')

        email = request.form.get('email')

        

        conn = get_db()

        conn.execute('UPDATE users SET name = ?, email = ? WHERE id = ?',

                    (name, email, current_user.id))

        conn.commit()

        conn.close()

        

        current_user.name = name

        current_user.email = email

        flash('Profile updated successfully!', 'success')

        return redirect(url_for('profile'))

    

    conn = get_db()

    stats = {

        'posts': conn.execute('SELECT COUNT(*) FROM items WHERE user_id = ?', (current_user.id,)).fetchone()[0],

        'claims': conn.execute('SELECT COUNT(*) FROM claims WHERE user_id = ?', (current_user.id,)).fetchone()[0]

    }

    conn.close()

    

    return render_template('profile.html', stats=stats)



@app.route('/post_item', methods=['GET', 'POST'])



@login_required



@user_only



def post_item():

    if request.method == 'POST':

        name = request.form.get('name')

        description = request.form.get('description')

        date = request.form.get('date')

        location = request.form.get('location')

        category = request.form.get('category')

        item_type = request.form.get('type')

        

        conn = get_db()

        cursor = conn.cursor()

        cursor.execute('''

            INSERT INTO items (user_id, name, description, date, location, category, type)

            VALUES (?, ?, ?, ?, ?, ?, ?)

        ''', (current_user.id, name,

        description, date, location, category, item_type))

        item_id = cursor.lastrowid



        # Handle multiple file uploads

        if 'images' in request.files:

            files = request.files.getlist('images')

            for file in files:

                if file and file.filename and allowed_file(file.filename):

                    filename = secure_filename(file.filename)

                    filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{filename}"

                    file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

                    

                    conn.execute('INSERT INTO item_images (item_id, filename) VALUES (?, ?)', (item_id, filename))

        

        conn.commit()

        conn.close()

        

        flash('Item posted successfully!', 'success')

        return redirect(url_for('browse'))

    

    return render_template('post_item.html')





@app.route('/edit_item/<int:item_id>', methods=['GET', 'POST'])





@login_required





@user_only





def edit_item(item_id):

    conn = get_db()

    item = conn.execute('SELECT * FROM items WHERE id = ?', (item_id,)).fetchone()



    if not item:

        flash('Item not found!', 'danger')

        conn.close()

        return redirect(url_for('browse'))



    if item['user_id'] != current_user.id:

        flash('You are not authorized to edit this item.', 'danger')

        conn.close()

        return redirect(url_for('item_detail', item_id=item_id))



    if request.method == 'POST':

        name = request.form.get('name')

        description = request.form.get('description')

        date = request.form.get('date')

        location = request.form.get('location')

        category = request.form.get('category')

        item_type = request.form.get('type')

        

        conn.execute('''

            UPDATE items 

            SET name = ?, description = ?, date = ?, location = ?, category = ?, type = ?

            WHERE id = ?

        ''', (name, description, date, location, category, item_type, item_id))



        # Handle new multiple file uploads

        if 'images' in request.files:

            files = request.files.getlist('images')

            for file in files:

                if file and file.filename and allowed_file(file.filename):

                    filename = secure_filename(file.filename)

                    filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{filename}"

                    file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

                    conn.execute('INSERT INTO item_images (item_id, filename) VALUES (?, ?)', (item_id, filename))

        

        conn.commit()

        conn.close()

        

        flash('Item updated successfully!', 'success')

        return redirect(url_for('item_detail', item_id=item_id))



    # Fetch existing images for the item

    item_images = conn.execute('SELECT * FROM item_images WHERE item_id = ?', (item_id,)).fetchall()

    conn.close()

    return render_template('edit_item.html', item=item, item_images=item_images)



@app.route('/browse')



@user_only



def browse():



    # Get filter parameters



    search = request.args.get('search', '')



    category = request.args.get('category', '')



    location = request.args.get('location', '')



    item_type = request.args.get('type', '')



    date_from = request.args.get('date_from', '')



    date_to = request.args.get('date_to', '')



    



    items = []



    # Check if any search/filter criteria are provided



    if search or category or location or item_type or date_from or date_to:



        query = '''



            SELECT items.*, users.name as user_name, MIN(item_images.filename) as image



            FROM items 



            JOIN users ON items.user_id = users.id 



            LEFT JOIN item_images ON items.id = item_images.item_id



            WHERE items.status = 'active'



        '''



        params = []



        if search:



            query += ' AND (items.name LIKE ? OR items.description LIKE ?)'



            params.extend([f'%{search}%', f'%{search}%'])



        if category:



            query += ' AND items.category = ?'



            params.append(category)



        if location:



            query += ' AND items.location LIKE ?'



            params.append(f'%{location}%')



        if item_type:



            query += ' AND items.type = ?'



            params.append(item_type)



        if date_from:



            query += ' AND items.date >= ?'



            params.append(date_from)



        if date_to:



            query += ' AND items.date <= ?'



            params.append(date_to)



        query += ' GROUP BY items.id ORDER BY items.created_at DESC'



        



        conn = get_db()



        items = conn.execute(query, params).fetchall()



        conn.close()



    



    return render_template('browse.html', items=items)



@app.route('/item/<int:item_id>')



@login_required



@user_only



def item_detail(item_id):

    conn = get_db()

    item = conn.execute('''

        SELECT items.*, users.name as user_name, users.email as user_email

        FROM items 

        JOIN users ON items.user_id = users.id 

        WHERE items.id = ?

    ''', (item_id,)).fetchone()

    

    if not item:

        flash('Item not found!', 'danger')

        conn.close()

        return redirect(url_for('browse'))

    

    # Get existing claims for this item

    claims = conn.execute('''

        SELECT claims.*, users.name as user_name 

        FROM claims 

        JOIN users ON claims.user_id = users.id 

        WHERE claims.item_id = ?

        ORDER BY claims.created_at DESC

    ''', (item_id,)).fetchall()



    # Get all images for this item

    item_images = conn.execute('SELECT * FROM item_images WHERE item_id = ?', (item_id,)).fetchall()

    

    conn.close()

    return render_template('item_detail.html', item=item, claims=claims, item_images=item_images)



@app.route('/claim/<int:item_id>', methods=['POST'])



@login_required



@user_only



def claim_item(item_id):

    message = request.form.get('message', '')

    proof_description = request.form.get('proof_description', '')

    

    # Handle file upload for proof image

    proof_image_path = None

    if 'proof_image' in request.files:

        file = request.files['proof_image']

        if file and file.filename and allowed_file(file.filename):

            filename = secure_filename(file.filename)

            filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{filename}"

            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))

            proof_image_path = filename



    conn = get_db()

    

    # Check the item status

    item = conn.execute('SELECT * FROM items WHERE id = ?', (item_id,)).fetchone()

    if item['status'] != 'active':

        flash('This item cannot be claimed.', 'warning')

        conn.close()

        return redirect(url_for('item_detail', item_id=item_id))



    # Check if user already claimed this item

    existing_claim = conn.execute(

        'SELECT * FROM claims WHERE item_id = ? AND user_id = ?',

        (item_id, current_user.id)

    ).fetchone()

    

    if existing_claim:

        flash('You have already claimed this item!', 'warning')

    else:

        # Add the claim

        conn.execute(

            'INSERT INTO claims (item_id, user_id, message, proof_image, proof_description) VALUES (?, ?, ?, ?, ?)',

            (item_id, current_user.id, message, proof_image_path, proof_description)

        )

        # Update the item status to 'claimed'

        conn.execute('UPDATE items SET status = ? WHERE id = ?', ('claimed', item_id))

        conn.commit()

        flash('Claim submitted successfully!', 'success')

    

    conn.close()

    return redirect(url_for('item_detail', item_id=item_id))



@app.route('/my_claims')

@login_required

def my_claims():

    conn = get_db()

    claims = conn.execute('''

        SELECT claims.*, items.name as item_name, items.type as item_type, items.image

        FROM claims 

        JOIN items ON claims.item_id = items.id 

        WHERE claims.user_id = ?

        ORDER BY claims.created_at DESC

    ''', (current_user.id,)).fetchall()

    conn.close()

    

    return render_template('my_claims.html', claims=claims)



@app.route('/my_posts')

@login_required

def my_posts():

    conn = get_db()

    items = conn.execute('''

        SELECT items.*, users.name as user_name 

        FROM items 

        JOIN users ON items.user_id = users.id 

        WHERE items.user_id = ?

        ORDER BY items.created_at DESC

    ''', (current_user.id,)).fetchall()

    conn.close()

    return render_template('my_posts.html', items=items)



@app.route('/delete_item/<int:item_id>', methods=['POST'])

@login_required

def delete_item(item_id):

    conn = get_db()

    item = conn.execute('SELECT * FROM items WHERE id = ?', (item_id,)).fetchone()

    

    if item and item['user_id'] == current_user.id:

        # Also delete associated claims

        conn.execute('DELETE FROM claims WHERE item_id = ?', (item_id,))

        conn.execute('DELETE FROM items WHERE id = ?', (item_id,))

        conn.commit()

        flash('Post deleted successfully!', 'success')

    else:

        flash('You are not authorized to delete this post.', 'danger')

        

    conn.close()

    return redirect(url_for('browse'))

# Admin routes
@app.route('/admin')
@admin_required
def admin_dashboard():
    conn = get_db()
    stats = {
        'total_users': conn.execute('SELECT COUNT(*) FROM users').fetchone()[0],
        'total_posts': conn.execute('SELECT COUNT(*) FROM items').fetchone()[0],
        'total_claims': conn.execute('SELECT COUNT(*) FROM claims').fetchone()[0],
        'pending_claims': conn.execute('SELECT COUNT(*) FROM claims WHERE status = "pending"').fetchone()[0],
        'approved_claims': conn.execute('SELECT COUNT(*) FROM claims WHERE status = "approved"').fetchone()[0],
        'lost_items': conn.execute('SELECT COUNT(*) FROM items WHERE type = "lost"').fetchone()[0],
        'found_items': conn.execute('SELECT COUNT(*) FROM items WHERE type = "found"').fetchone()[0]
    }
    conn.close()
    
    return render_template('admin/dashboard.html', stats=stats)

@app.route('/admin/users')
@admin_required
def admin_users():
    conn = get_db()
    users = conn.execute('SELECT * FROM users ORDER BY created_at DESC').fetchall()
    conn.close()
    return render_template('admin/users.html', users=users)

@app.route('/admin/user/<int:user_id>/toggle_role', methods=['POST'])
@admin_required
def toggle_user_role(user_id):
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    
    if user:
        new_role = 'user' if user[4] == 'admin' else 'admin'
        conn.execute('UPDATE users SET role = ? WHERE id = ?', (new_role, user_id))
        conn.commit()
        flash(f'User role updated to {new_role}!', 'success')
    
    conn.close()
    return redirect(url_for('admin_users'))

@app.route('/admin/user/<int:user_id>/toggle_status', methods=['POST'])
@admin_required
def toggle_user_status(user_id):
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    
    if user:
        new_status = 0 if user[5] == 1 else 1
        conn.execute('UPDATE users SET active = ? WHERE id = ?', (new_status, user_id))
        conn.commit()
        status_text = 'activated' if new_status == 1 else 'deactivated'
        flash(f'User {status_text} successfully!', 'success')
    
    conn.close()
    return redirect(url_for('admin_users'))

@app.route('/admin/posts')
@admin_required
def admin_posts():
    conn = get_db()
    posts = conn.execute('''
        SELECT items.*, users.name as user_name 
        FROM items 
        JOIN users ON items.user_id = users.id 
        ORDER BY items.created_at DESC
    ''').fetchall()
    conn.close()
    return render_template('admin/posts.html', posts=posts)

@app.route('/admin/post/<int:post_id>/toggle_status', methods=['POST'])
@admin_required
def toggle_post_status(post_id):
    conn = get_db()
    post = conn.execute('SELECT * FROM items WHERE id = ?', (post_id,)).fetchone()
    
    if post:
        new_status = 'inactive' if post[9] == 'active' else 'active'
        conn.execute('UPDATE items SET status = ? WHERE id = ?', (new_status, post_id))
        conn.commit()
        flash(f'Post status updated to {new_status}!', 'success')
    
    conn.close()
    return redirect(url_for('admin_posts'))

@app.route('/admin/claims')
@admin_required
def admin_claims():
    conn = get_db()
    claims = conn.execute('''
        SELECT claims.*, items.name as item_name, users.name as user_name
        FROM claims 
        JOIN items ON claims.item_id = items.id 
        JOIN users ON claims.user_id = users.id 
        ORDER BY claims.created_at DESC
    ''').fetchall()
    conn.close()
    return render_template('admin/claims.html', claims=claims)

@app.route('/admin/claim/<int:claim_id>/update', methods=['POST'])
@admin_required
def update_claim_status(claim_id):
    status = request.form.get('status')
    
    if status in ['approved', 'rejected']:
        conn = get_db()
        claim = conn.execute('SELECT * FROM claims WHERE id = ?', (claim_id,)).fetchone()
        if claim:
            if status == 'approved':
                conn.execute('UPDATE claims SET status = ?, collection_location = ? WHERE id = ?', (status, 'AD Building', claim_id))
            else:
                conn.execute('UPDATE claims SET status = ? WHERE id = ?', (status, claim_id))
            conn.commit()
            flash(f'Claim {status} successfully!', 'success')
        conn.close()
    
    return redirect(url_for('admin_claims'))

@app.route('/admin/reports', methods=['GET', 'POST'])
@admin_required
def admin_reports():
    conn = get_db()
    
    if request.method == 'POST':
        month = request.form.get('month')
        if not month:
            flash('Please select a month.', 'warning')
            return redirect(url_for('admin_reports'))

        start_date = f"{month}-01"
        # Correctly calculate the end of the month
        import calendar
        year, month_num = map(int, month.split('-'))
        last_day = calendar.monthrange(year, month_num)[1]
        end_date = f"{month}-{last_day}"

        # Query data for the selected month
        items = conn.execute('''
            SELECT * FROM items 
            WHERE date BETWEEN ? AND ?
            ORDER BY created_at DESC
        ''', (start_date, end_date)).fetchall()

        claims = conn.execute('''
            SELECT claims.*, items.name as item_name, users.name as user_name
            FROM claims
            JOIN items ON claims.item_id = items.id
            JOIN users ON claims.user_id = users.id
            WHERE claims.created_at BETWEEN ? AND ?
            ORDER BY claims.created_at DESC
        ''', (start_date, end_date)).fetchall()

        conn.close()
        
        # Format month for display
        from datetime import datetime
        month_display = datetime.strptime(month, '%Y-%m').strftime('%B %Y')

        return render_template('admin/monthly_report.html', items=items, claims=claims, month=month_display)

    # Original GET request logic for the main reports page
    stats = {
        'total_users': conn.execute('SELECT COUNT(*) FROM users').fetchone()[0],
        'active_users': conn.execute('SELECT COUNT(*) FROM users WHERE active = 1').fetchone()[0],
        'total_posts': conn.execute('SELECT COUNT(*) FROM items').fetchone()[0],
        'active_posts': conn.execute('SELECT COUNT(*) FROM items WHERE status = "active"').fetchone()[0],
        'total_claims': conn.execute('SELECT COUNT(*) FROM claims').fetchone()[0],
        'pending_claims': conn.execute('SELECT COUNT(*) FROM claims WHERE status = "pending"').fetchone()[0],
        'approved_claims': conn.execute('SELECT COUNT(*) FROM claims WHERE status = "approved"').fetchone()[0],
        'rejected_claims': conn.execute('SELECT COUNT(*) FROM claims WHERE status = "rejected"').fetchone()[0],
        'lost_items': conn.execute('SELECT COUNT(*) FROM items WHERE type = "lost"').fetchone()[0],
        'found_items': conn.execute('SELECT COUNT(*) FROM items WHERE type = "found"').fetchone()[0]
    }
    
    categories = conn.execute('''
        SELECT category, COUNT(*) as count 
        FROM items 
        GROUP BY category 
        ORDER BY count DESC
    ''').fetchall()

    locations = conn.execute('''
        SELECT location, COUNT(*) as count
        FROM items
        GROUP BY location
        ORDER BY count DESC
        LIMIT 10
    ''').fetchall()

    total_claims = stats.get('total_claims', 0)
    approved_claims = stats.get('approved_claims', 0)
    resolution_rate = (approved_claims / total_claims * 100) if total_claims > 0 else 0
    
    conn.close()
    
    return render_template('admin/reports.html', stats=stats, categories=categories, locations=locations, resolution_rate=resolution_rate)

@app.route('/notifications/mark-as-read/<int:notification_id>', methods=['POST'])
@login_required
def mark_as_read(notification_id):
    conn = get_db()
    conn.execute('UPDATE notifications SET is_read = 1 WHERE id = ? AND user_id = ?', (notification_id, current_user.id))
    conn.commit()
    conn.close()
    return redirect(request.referrer or url_for('index'))

if __name__ == '__main__':
    # Initialize database if it doesn't exist
    if not os.path.exists('database.db'):
        init_database()
    
    migrate_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
