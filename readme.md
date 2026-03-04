# SVU Lost & Found Portal

## Overview

The SVU Lost & Found Portal is a full-stack web application built with Flask that enables university students and staff to report and claim lost or found items. The system provides a centralized platform for managing lost property with role-based access control, separating regular user functionality from administrative oversight.

The application supports posting items with detailed descriptions, images, locations, and categories, while providing search and filtering capabilities to help users find relevant items. A claims system allows users to request items they believe belong to them, with administrators having the authority to approve or reject these claims.

## Recent Changes

**October 13, 2024** - Complete Portal Implementation
- ✅ Built complete Lost & Found Web Portal from scratch with Flask, SQLite3, and Jinja2
- ✅ Integrated SVU logo on all pages through base template inheritance
- ✅ Implemented secure user authentication with Flask-Login and password hashing
- ✅ Created comprehensive item posting system with image upload and category selection
- ✅ Built advanced browse page with search and multi-criteria filtering (category, location, date range, type)
- ✅ Developed claim management system with pending/approved/rejected workflow
- ✅ Created admin dashboard with user management, post moderation, and claim approval
- ✅ Added reports & analytics dashboard for administrators
- ✅ Implemented CSRF protection across all POST forms using Flask-WTF
- ✅ Added dedicated route for serving uploaded images securely
- ✅ Applied responsive Bootstrap 5 design with custom animations and branding
- ✅ Created seed data with test accounts (Admin: admin@svu.edu/admin123, User: john@svu.edu/user123)
- ✅ Configured Flask workflow running on port 5000
- ✅ Updated design to professional dark theme with network pattern hero section
- ✅ Added feature cards section (Quick Reporting, Items, Admin Verified, My Claims)

**Test Accounts:**
- Admin: `kadapa@svu.edu` / `kadapa123`
- User: `bobby@svu.edu` / `bobby123`
- User: `sarah@svu.edu` / `user123`

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Web Framework & Templating
**Problem:** Need a lightweight Python web framework with built-in template support  
**Solution:** Flask with Jinja2 templating engine  
**Rationale:** Flask provides a minimal yet powerful framework for rapid development. Jinja2 templates enable server-side rendering with template inheritance, reducing code duplication across pages. The combination allows for clean separation of business logic and presentation.

**Pros:**
- Minimal boilerplate and easy to learn
- Built-in development server
- Flexible and unopinionated architecture
- Strong community support

**Cons:**
- No built-in ORM (using raw SQLite queries instead)
- Manual configuration for security features required

### Authentication & Authorization
**Problem:** Secure user authentication and role-based access control  
**Solution:** Flask-Login for session management with Werkzeug password hashing  
**Architecture:**
- Session-based authentication using Flask sessions
- Password hashing with Werkzeug's `generate_password_hash` and `check_password_hash`
- Custom `User` class implementing `UserMixin` for Flask-Login integration
- Decorator pattern for protecting routes (`@login_required`, `@admin_required`)
- Role-based access with 'admin' and 'user' roles stored in database

**Rationale:** Flask-Login provides proven session management without the complexity of JWT tokens. Werkzeug's password utilities offer bcrypt-level security without external dependencies.

**Alternatives Considered:** JWT tokens would add unnecessary complexity for a session-based application without offline access requirements.

### Data Storage
**Problem:** Need persistent storage for users, items, and claims  
**Solution:** SQLite3 database with normalized schema  
**Schema Design:**
- `users` table: Stores authentication credentials, roles, and account status
- `items` table: Lost/found items with foreign key to users
- `claims` table: Junction table linking users to items they're claiming

**Rationale:** SQLite provides zero-configuration embedded database suitable for small to medium deployments. No separate database server required, simplifying deployment on platforms like Replit.

**Pros:**
- No server setup or configuration
- File-based storage is portable
- ACID compliance
- Sufficient for university-scale deployments

**Cons:**
- Limited concurrent write scalability
- No built-in replication
- Single-file can be limiting for very large datasets

**Migration Path:** The architecture could migrate to PostgreSQL by switching connection strings and minor query syntax adjustments.

### Security Implementation
**Problem:** Protect against common web vulnerabilities  
**Solution:** Multi-layered security approach  
**Components:**
- CSRF Protection via Flask-WTF's `CSRFProtect`
- File upload validation (type checking, filename sanitization with `secure_filename`)
- Size limits on uploads (16MB max)
- SQL injection prevention through parameterized queries
- Session secret key for cryptographic signing

**Rationale:** Defense-in-depth approach addresses OWASP Top 10 vulnerabilities appropriate for an educational institution.

### File Upload System
**Problem:** Handle image uploads for lost/found items  
**Solution:** Local filesystem storage with security controls  
**Implementation:**
- Dedicated `uploads/` directory
- Whitelisted file extensions (png, jpg, jpeg, gif)
- Werkzeug's `secure_filename()` prevents directory traversal
- File size limits prevent DoS attacks

**Alternatives Considered:** Cloud storage (S3, Cloudinary) would add external dependencies and cost, unnecessary for initial deployment.

### Frontend Architecture
**Problem:** Responsive, accessible user interface  
**Solution:** Server-side rendering with Bootstrap 5  
**Components:**
- Bootstrap 5 for responsive grid and components
- Font Awesome for iconography
- Custom CSS for branding and animations
- Template inheritance via Jinja2 base template

**Rationale:** Server-side rendering reduces JavaScript complexity and improves initial page load. Bootstrap provides accessibility features out of the box.

**Pros:**
- No build process required
- Progressive enhancement friendly
- Accessible by default
- Works without JavaScript

**Cons:**
- Full page reloads for interactions
- Higher server rendering load

### Application Initialization
**Problem:** Database setup and seeding for development  
**Solution:** Separate initialization scripts  
**Components:**
- `init_db.py`: Creates database schema
- `seed_data.py`: Populates sample data for testing

**Rationale:** Separating initialization from application logic allows for clean deployments and easy database resets during development.

### Routing Architecture
**Problem:** Organize application endpoints logically  
**Solution:** Flat route structure with role-based segregation  
**Organization:**
- Public routes: index, browse, item detail
- Authenticated routes: post items, claims, profile
- Admin routes: dashboard, user/post/claim management, reports
- Utility routes: file serving, logout

**Rationale:** Flat structure is appropriate for the application's moderate size. Admin routes are protected by decorator rather than blueprint, keeping the codebase simple.

## External Dependencies

### Python Packages
- **Flask** (web framework): Core application framework
- **Flask-Login**: Session management and user authentication
- **Flask-WTF**: CSRF protection for forms
- **Werkzeug**: Password hashing and file utilities (included with Flask)

### Frontend Libraries (CDN)
- **Bootstrap 5.3.0**: UI component library and responsive grid
- **Font Awesome 6.4.0**: Icon library for UI elements

### Database
- **SQLite3**: Embedded relational database (Python standard library)
  - No separate server required
  - File-based storage: `database.db`
  - Tables: users, items, claims

### File Storage
- **Local Filesystem**: Image uploads stored in `uploads/` directory
  - No external storage service required
  - Supported formats: PNG, JPG, JPEG, GIF
  - Maximum file size: 16MB

### Environment Configuration
- **SESSION_SECRET**: Environment variable for Flask session encryption
  - Falls back to development key if not set
  - Should be set in production deployments

### No External APIs
The application currently operates entirely standalone without external API integrations. All functionality is self-contained within the Flask application and SQLite database.
