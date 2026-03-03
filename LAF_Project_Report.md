# A MINOR PROJECT REPORT ON

# SVU COLLEGE OF CM&CS
# LOST AND FOUND PORTAL (LAF)

Project Report Submitted in Partial Fulfilment for the Award of Degree of

## MASTER OF COMPUTER APPLICATIONS

---

**Submitted By:**

| Student Name | Roll Number |
|---|---|
| [Your Name 1] | [Roll No. 1] |
| [Your Name 2] | [Roll No. 2] |
| [Your Name 3] | [Roll No. 3] |

Under the Esteemed Guidance of

**[Guide Name]**

**DEPARTMENT OF COMPUTER & MANAGEMENT SCIENCES**
**SRI VENKATESWARA UNIVERSITY COLLEGE OF CM&CS**
**TIRUPATI – 517502**

---

## CERTIFICATE

This is to certify that the project entitled **"LOST AND FOUND PORTAL (LAF)"** is a bonafide work carried out by the above-mentioned students in partial fulfilment of the requirements for the Award of Degree of **Master of Computer Applications** from Sri Venkateswara University College of CM&CS, Tirupati.

This Minor Project has been supervised and evaluated by the undersigned. It is found to be satisfactory and is approved for submission.

**Project Guide:**
[Guide Name]
Assistant Professor,
Dept. of CM&CS,
SVU College of CM&CS

**Head of Department:**
[HOD Name]
Professor & Head,
Dept. of CM&CS,
SVU College of CM&CS

---

## DECLARATION

We hereby declare that the project work entitled **"LOST AND FOUND PORTAL (LAF)"** submitted to the Department of Computer & Management Sciences, Sri Venkateswara University, is a record of original work done by us under the guidance of [Guide Name], Assistant Professor, Department of CM&CS, SVU College of CM&CS, Tirupati, and this project work has not been submitted elsewhere for the award of any degree or diploma.

**Place:** Tirupati
**Date:**

| Signature | Name | Roll No. |
|---|---|---|
| | [Name 1] | [Roll No. 1] |
| | [Name 2] | [Roll No. 2] |
| | [Name 3] | [Roll No. 3] |

---

## ACKNOWLEDGEMENT

We take immense pleasure in expressing our deep sense of gratitude to all those who have supported and guided us throughout the course of this project. We are sincerely grateful to our project guide **[Guide Name]**, Assistant Professor, Department of CM&CS, SVU College of CM&CS, for their invaluable guidance, constant encouragement, and constructive suggestions throughout the development of this project.

We express our heartfelt thanks to **[HOD Name]**, Professor & Head, Department of CM&CS, for providing us with the necessary infrastructure and an excellent academic environment to carry out this project.

We also thank the **Principal, SVU College of CM&CS**, for the support and resources made available to us. We are grateful to all the faculty members of our department for their continuous motivation and academic support.

Last but not least, we express our sincere thanks to our family and friends for their constant moral support and encouragement throughout the project.

---

## ABSTRACT

The **SVU Lost and Found Portal (LAF)** is a full-stack web application developed using the Flask framework for Sri Venkateswara University. The system provides a centralized digital platform for university students and staff to report, search, browse, and claim lost or found items within the campus.

Traditional lost-and-found processes are inefficient — items are reported verbally or written on notice boards, making it difficult to match lost items with found ones. The LAF system overcomes these limitations by digitizing the entire process with role-based access control, image upload support, and a structured claims management workflow.

The system supports two major roles: **Users** (students/staff) who can post lost or found items, browse the collection, and submit claims; and **Administrators** who can moderate content, manage users, approve or reject claims, and generate reports. The application is secured with CSRF protection, hashed passwords, parameterized SQL queries, and session-based authentication.

The system is built with Python (Flask), SQLite3 for database management, and Bootstrap 5 for a responsive front-end interface. The project ensures accuracy, transparency, and a user-friendly experience for resolution of lost item cases within the university campus.

---

## TABLE OF CONTENTS (INDEX)

| S.No | Chapter / Section | Page No. |
|------|-------------------|----------|
| | Certificate | ii |
| | Declaration | iii |
| | Acknowledgement | iv |
| | Abstract | v |
| | List of Figures | viii |
| | List of Tables | ix |
| **1** | **INTRODUCTION** | |
| 1.1 | About the Project | 1 |
| 1.2 | Problem Statement | 2 |
| 1.3 | Objectives of the System | 3 |
| 1.4 | Scope of the Project | 4 |
| **2** | **FEASIBILITY STUDY** | |
| 2.1 | Technical Feasibility | 5 |
| 2.2 | Operational Feasibility | 6 |
| 2.3 | Economic Feasibility | 7 |
| **3** | **SYSTEM ANALYSIS** | |
| 3.1 | Existing System | 8 |
| 3.2 | Proposed System | 9 |
| 3.3 | Advantages of Proposed System | 10 |
| **4** | **SYSTEM REQUIREMENTS** | |
| 4.1 | Hardware Requirements | 11 |
| 4.2 | Software Requirements | 12 |
| **5** | **SYSTEM DESIGN** | |
| 5.1 | System Architecture | 13 |
| 5.2 | Database Design | 14 |
| 5.3 | Module Description | 18 |
| 5.4 | UML Diagrams | 20 |
| 5.4.1 | Use Case Diagram | 20 |
| 5.4.2 | Class Diagram | 22 |
| 5.4.3 | Sequence Diagram | 24 |
| 5.4.4 | Activity Diagram | 26 |
| 5.5 | Data Flow Diagram | 28 |
| **6** | **IMPLEMENTATION** | |
| 6.1 | Technologies Used | 30 |
| 6.2 | Module Implementation | 32 |
| **7** | **TESTING** | |
| 7.1 | Types of Testing | 36 |
| 7.2 | Test Cases | 37 |
| **8** | **CONCLUSION AND FUTURE SCOPE** | |
| 8.1 | Conclusion | 40 |
| 8.2 | Future Scope | 41 |
| | Source Code | 42 |
| | Output Screenshots | 60 |
| | References | 70 |

---

# CHAPTER 1: INTRODUCTION

## 1.1 ABOUT PROJECT:

The **Lost and Found Portal (LAF)** is a software-based web application designed to automate and digitize the process of reporting, browsing, and claiming lost or found items at Sri Venkateswara University campus. Traditional manual methods of managing lost-and-found items, such as verbal reports or notice boards, are time-consuming, error-prone, and provide no systematic way to match lost items with found ones.

The LAF system aims to overcome these limitations by providing a centralized, accessible, and interactive digital platform. It enables university students and staff to post details about items they have lost or found, along with photographs, locations, and descriptions. Other users can then browse and filter these postings to identify their lost belongings and submit a formal claim.

The system allows two categories of authorized users — regular users (students/staff) and administrators. Regular users can register, log in, post item reports with images, browse and filter all active listings, and submit item claims with proof descriptions. Administrators have elevated privileges to approve or reject claims, moderate posts, manage user accounts, and generate detailed statistical reports.

The LAF portal improves efficiency by reducing manual effort and processing time. The system records item details digitally, supports image uploads for easy identification, and notifies users about their claim statuses. It ensures only verified, active users can participate in the process, with security enforced through hashed passwords, CSRF protection, and session-based authentication.

In conclusion, the LAF system provides a reliable, efficient, and user-friendly platform for resolving lost-and-found cases within the university campus. By automating and streamlining the process, the portal enhances transparency, reduces manual workload, and helps return misplaced items to their rightful owners more effectively.

## 1.2 PROBLEM STATEMENT:

Sri Venkateswara University campus hosts thousands of students and staff members daily. It is common for individuals to misplace or lose personal belongings such as ID cards, books, stationery, electronic gadgets, water bottles, keys, and other items. The current process for handling lost-and-found items is entirely manual — individuals verbally report to offices or post handwritten notices on bulletin boards.

This approach suffers from several critical drawbacks:

- **Lack of Visibility:** Lost item notices on physical boards are easily missed, removed, or damaged.
- **No Systematic Matching:** There is no efficient mechanism to match a posted lost item with a found item reported by another individual.
- **Geographic Limitation:** A physical notice board can only be seen by those physically present at that location.
- **No Accountability:** There is no tracking or verification of claims made on found items, leading to potential misuse.
- **Data Loss:** Handwritten records are not permanent and are lost over time.
- **No Notification System:** Once an item is posted, there is no way to alert potentially interested users.

These inefficiencies result in a very low rate of item recovery and create frustration among students and staff. A digital solution is necessary to address these challenges systematically and transparently.

## 1.3 OBJECTIVES OF THE SYSTEM:

The primary objectives of the SVU Lost and Found Portal (LAF) are:

1. To provide a **centralized digital platform** for reporting and browsing lost and found items within the SVU campus.
2. To enable **user registration and authentication** with role-based access control (Admin and User roles).
3. To allow users to **post detailed item reports** including name, description, category, date, location, and photographs.
4. To provide **advanced search and filter capabilities** so that users can quickly find relevant postings (by keyword, category, location, date range, and type).
5. To implement a **structured claims management workflow** where users can submit claims with proof descriptions and images.
6. To provide **administrators** with tools for claim approval/rejection, post moderation, user management, and analytics reporting.
7. To ensure **data security** through CSRF protection, password hashing, and parameterized database queries.
8. To send **in-app notifications** to users upon important events such as registration and claim updates.

## 1.4 SCOPE OF THE PROJECT:

The LAF portal is specifically developed for use within the Sri Venkateswara University campus ecosystem. The scope of the project includes:

- **User Registration and Authentication:** Any SVU student or staff member can register with their name and email address.
- **Item Reporting:** Users can report both lost and found items with up to multiple images, descriptions, category labels, and campus location information.
- **Item Browsing:** All registered users can browse the active item listings with filters for keyword, category, location, date range, and item type.
- **Claims Submission:** Users can submit a claim for a found item with a proof description and/or a proof image.
- **Administrative Control:** Admins can manage all users, moderate item postings, approve or reject claims, and view analytical reports.
- **Reports & Analytics:** The admin can generate monthly reports and view statistical summaries of items, claims, and resolution rates.

The system is currently designed for a single university campus. Future expansions could include department-specific portals, email-based notifications, and integration with university identity systems.

---

# CHAPTER 2: FEASIBILITY STUDY

## 2.1 TECHNICAL FEASIBILITY:

The technical feasibility of the LAF System was assessed by evaluating the availability of the required technologies, the technical competence of the development team, and whether the project goals can be achieved using the chosen technology stack.

**Assessment Result: FEASIBLE**

| Factor | Evaluation |
|---|---|
| Development Framework | Flask (Python) — lightweight, well-documented, widely used |
| Database | SQLite3 — zero-configuration, embedded, file-based relational database |
| Frontend | Bootstrap 5 + Font Awesome — responsive, accessible, CDN-based |
| Authentication | Flask-Login + Werkzeug password hashing — proven and secure |
| Security | Flask-WTF CSRF protection, parameterized queries, file validation |
| Hosting | Can be deployed on any Python-compatible web host (Linux/Windows) |
| Team Expertise | Adequate familiarity with Python, Flask, HTML/CSS, and SQL |

The technology stack is modern, widely adopted, and sufficient to deliver all planned features within the project timeline.

## 2.2 OPERATIONAL FEASIBILITY:

The operational feasibility study determines whether the proposed system can be effectively used within the university environment by the intended users.

- **Ease of Use:** The system uses a clean, intuitive Bootstrap-based interface. Users can register and start posting/browsing without any technical training.
- **User Acceptance:** The web-based interface is accessible from any browser on desktop or mobile devices, requiring no special software installation.
- **Admin Oversight:** The admin dashboard provides a centralized view for managing users, posts, and claims efficiently.
- **Availability:** The system can be made available around the clock through server deployment.
- **Maintenance:** The flat codebase and SQLite database make maintenance and updates straightforward.

**Assessment Result: FEASIBLE**

## 2.3 ECONOMIC FEASIBILITY:

The economic feasibility study evaluates the cost-benefit ratio of the proposed system.

- **Development Cost:** The system uses entirely open-source technologies (Python, Flask, SQLite, Bootstrap). No licensing fees are required.
- **Infrastructure Cost:** The application can be hosted on a modest server. SQLite requires no separate database server, minimizing infrastructure costs.
- **Operational Cost:** Web hosting and routine maintenance are the only ongoing costs.
- **Benefits:** The system eliminates the cost of printing notice boards, reduces administrative effort in manual record-keeping, and increases the rate of item recovery.

**Assessment Result: ECONOMICALLY FEASIBLE** — The cost of development is minimal compared to the long-term operational benefits.

---

# CHAPTER 3: SYSTEM ANALYSIS

## 3.1 EXISTING SYSTEM:

The current process for handling lost and found items at Sri Venkateswara University is entirely manual. The following methods are currently in use:

1. **Physical Notice Boards:** Students and staff pin handwritten notes on common bulletin boards across campus to report lost or found items.
2. **Word of Mouth:** Individuals verbally inform friends, class groups, and department offices about lost items.
3. **Office Registers:** Security offices or administrative departments maintain handwritten logs of found items deposited with them.

**Disadvantages of the Existing System:**

- Notices fade, fall off, or are removed, causing the information to be permanently lost.
- No searchability — a user cannot search across all reported items at once.
- No verification mechanism for claims — anyone can claim a found item without proof.
- No accountability or audit trail for item recovery.
- Information is limited to those who physically visit the notice board.
- No formal notification when a potential match is found.
- Very low item recovery rate due to poor visibility.

## 3.2 PROPOSED SYSTEM:

The SVU Lost and Found Portal (LAF) is a centralized, web-based system designed to overcome all the limitations of the existing system. The key features of the proposed system are:

1. **Digital Item Reporting:** Users can post lost or found items online with text descriptions, photographs, location, category, and date.
2. **Searchable Database:** All posted items are stored in a central database and are searchable and filterable using multiple criteria.
3. **Structured Claims Workflow:** Users can submit a claim with a proof description and proof image. The claim goes through a formal pending → approved/rejected workflow overseen by an admin.
4. **Role-Based Access Control:** The system defines two roles — Admin and User — each with specifically defined permissions.
5. **Admin Dashboard:** Administrators can oversee all users, posts, and claims from a single panel.
6. **Reports & Analytics:** Admins can view platform statistics and generate monthly reports.
7. **In-App Notifications:** The system notifies users upon registration and relevant events.
8. **Security:** CSRF protection, hashed passwords, and SQL injection prevention are built in.

## 3.3 ADVANTAGES OF THE PROPOSED SYSTEM:

- **24/7 Accessibility:** The portal is available at any time from any internet-connected device.
- **Centralized Record-Keeping:** All item and claim data is permanently stored in the database.
- **Fast Item Matching:** Users can search all postings in seconds using keyword and filter-based search.
- **Accountability:** Claims are tied to registered user accounts, ensuring traceability.
- **Proof Verification:** Users must submit proof (description/image) to support their claim.
- **Admin Oversight:** Admins maintain final authority over all claim approvals.
- **Transparent Workflow:** Users can track the status of their own claims (pending/approved/rejected).
- **Scalability:** The system can be expanded with more features in future iterations.

---

# CHAPTER 4: SYSTEM REQUIREMENTS

## 4.1 HARDWARE REQUIREMENTS:

| Component | Minimum Requirement |
|---|---|
| Processor | Intel Core i3 / AMD Ryzen 3 (or equivalent) |
| RAM | 4 GB |
| Hard Disk | 20 GB (for OS, Application, and Database) |
| Network | Broadband Internet connection (for web-based access) |
| Display | 1024 × 768 resolution or higher |
| Input Devices | Keyboard, Mouse |

## 4.2 SOFTWARE REQUIREMENTS:

| Component | Specification |
|---|---|
| Operating System | Windows 10/11 / Ubuntu 20.04+ / macOS |
| Programming Language | Python 3.10+ |
| Web Framework | Flask 3.0+ |
| Database | SQLite3 (Python Standard Library) |
| Authentication Library | Flask-Login |
| Security Library | Flask-WTF (CSRF Protection), Werkzeug |
| Frontend Framework | Bootstrap 5.3.0 (CDN) |
| Icon Library | Font Awesome 6.4.0 (CDN) |
| Browser | Google Chrome / Mozilla Firefox / Microsoft Edge (Latest Version) |
| IDE / Editor | VS Code / PyCharm |

---

# CHAPTER 5: SYSTEM DESIGN

## 5.1 SYSTEM ARCHITECTURE:

The LAF Portal follows a **three-tier client-server architecture**:

```
┌────────────────────────────────────────────┐
│              PRESENTATION TIER             │
│  Browser (Chrome / Firefox / Edge)         │
│  Bootstrap 5 | Font Awesome | Custom CSS   │
└────────────────────┬───────────────────────┘
                     │ HTTP Requests/Responses
┌────────────────────▼───────────────────────┐
│             APPLICATION TIER               │
│     Flask Web Framework (Python)           │
│  ┌────────┐ ┌──────────┐ ┌─────────────┐  │
│  │ Routes │ │Templates │ │  Auth/Auth  │  │
│  │(app.py)│ │(Jinja2)  │ │(Flask-Login)│  │
│  └────────┘ └──────────┘ └─────────────┘  │
│         Flask-WTF CSRF │ Werkzeug          │
└────────────────────┬───────────────────────┘
                     │ SQL Queries
┌────────────────────▼───────────────────────┐
│               DATA TIER                    │
│     SQLite3 Database (database.db)         │
│  Users | Items | Claims | Notifications    │
│  item_images | password_reset_tokens       │
│    Local Filesystem: uploads/              │
└────────────────────────────────────────────┘
```

**Request–Response Flow:**
1. The user interacts with the web interface via a browser.
2. The browser sends an HTTP request to the Flask application running on the server.
3. Flask routes the request to the appropriate handler function in `app.py`.
4. The handler queries or writes to the SQLite database as needed.
5. The result is rendered using a Jinja2 HTML template.
6. The rendered HTML response is returned to the browser and displayed to the user.

## 5.2 DATABASE DESIGN:

The application uses SQLite3 with a normalized relational schema consisting of 6 tables.

### 5.2.1 USERS TABLE:

Stores authentication and identity information for all registered users.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique user identifier |
| name | TEXT | NOT NULL | Full name of the user |
| email | TEXT | UNIQUE, NOT NULL | User's email address (login credential) |
| password | TEXT | NOT NULL | Hashed password (Werkzeug bcrypt) |
| role | TEXT | DEFAULT 'user' | Role: 'user' or 'admin' |
| active | INTEGER | DEFAULT 1 | Account status: 1 = Active, 0 = Inactive |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Account creation date/time |

### 5.2.2 ITEMS TABLE:

Stores all lost and found item postings submitted by users.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique item identifier |
| user_id | INTEGER | NOT NULL, FK → users(id) | ID of the user who posted the item |
| name | TEXT | NOT NULL | Item name / title |
| description | TEXT | — | Detailed description of the item |
| image | TEXT | — | Legacy single image filename field |
| date | TEXT | NOT NULL | Date item was lost or found |
| location | TEXT | NOT NULL | Campus location where item was lost/found |
| category | TEXT | NOT NULL | Item category (e.g., Electronics, Books) |
| type | TEXT | NOT NULL | Item type: 'lost' or 'found' |
| status | TEXT | DEFAULT 'active' | Status: active / claimed / inactive |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Date/time the post was created |

### 5.2.3 ITEM_IMAGES TABLE:

Supports multiple images per item posting.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique image record ID |
| item_id | INTEGER | NOT NULL, FK → items(id) CASCADE | Associated item ID |
| filename | TEXT | NOT NULL | Stored filename (timestamped) |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Upload date/time |

### 5.2.4 CLAIMS TABLE:

Records all claim requests submitted by users for found items.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique claim ID |
| item_id | INTEGER | NOT NULL, FK → items(id) | The item being claimed |
| user_id | INTEGER | NOT NULL, FK → users(id) | The user making the claim |
| status | TEXT | DEFAULT 'pending' | Status: pending / approved / rejected |
| message | TEXT | — | Claimant's message / description |
| collection_location | TEXT | — | Where the item can be collected (set on approval) |
| proof_image | TEXT | — | Uploaded proof image filename |
| proof_description | TEXT | — | Text description as proof of ownership |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Claim submission date/time |

### 5.2.5 NOTIFICATIONS TABLE:

Stores in-app notifications for users.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique notification ID |
| user_id | INTEGER | NOT NULL, FK → users(id) | Recipient user ID |
| message | TEXT | NOT NULL | Notification message text |
| is_read | INTEGER | DEFAULT 0 | Read status: 0 = Unread, 1 = Read |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Notification creation date/time |

### 5.2.6 PASSWORD_RESET_TOKENS TABLE:

Manages secure password reset tokens.

| Column Name | Data Type | Constraints | Description |
|---|---|---|---|
| id | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique token ID |
| user_id | INTEGER | NOT NULL, FK → users(id) | Associated user ID |
| token | TEXT | UNIQUE, NOT NULL | Cryptographically secure token string |
| expires_at | TIMESTAMP | NOT NULL | Token expiry date/time (1 hour validity) |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | Token creation date/time |

### 5.2.7 ENTITY-RELATIONSHIP (ER) DIAGRAM:

```
┌──────────┐     posts      ┌──────────┐     has      ┌─────────────┐
│  USERS   │──────────────►│  ITEMS   │──────────────►│ ITEM_IMAGES │
│ id (PK)  │               │ id (PK)  │               │ id (PK)     │
│ name     │               │ user_id  │               │ item_id(FK) │
│ email    │               │ name     │               │ filename    │
│ password │               │ desc     │               │ created_at  │
│ role     │               │ date     │               └─────────────┘
│ active   │◄──────────────│ location │
│created_at│    submits    │ category │
└────┬─────┘               │ type     │
     │                     │ status   │
     │  submits            └────┬─────┘
     │                          │ receives
     ▼                          ▼
┌──────────┐          ┌──────────────┐
│  CLAIMS  │          │NOTIFICATIONS │
│ id (PK)  │          │ id (PK)      │
│item_id   │          │ user_id (FK) │
│user_id   │          │ message      │
│ status   │          │ is_read      │
│ message  │          │ created_at   │
│proof_img │          └──────────────┘
│proof_desc│
│created_at│
└──────────┘
```

## 5.3 MODULE DESCRIPTION:

The LAF Portal is divided into the following core functional modules:

### Module 1: User Authentication Module
This module manages all user-related authentication operations. It includes:
- **User Registration:** New users provide their name, email, and password. Passwords are hashed using Werkzeug's `generate_password_hash` before storage.
- **User Login:** Credentials are validated against the database. Flask-Login manages the session upon successful authentication.
- **User Logout:** User sessions are terminated securely.
- **Forgot Password:** A secure token is generated and a reset link is produced that is valid for 1 hour.
- **Reset/Change Password:** Users can reset their password using the token link or change it from their profile page.

### Module 2: Item Management Module
This module handles all operations related to lost and found item postings.
- **Post Item:** Authenticated users can submit a new item report (lost or found) with a title, description, date, location, category, type, and one or more photographs.
- **Browse Items:** All users can search and filter active item listings by keyword, category, location, date range, and type (lost/found).
- **Item Detail:** Each item has a dedicated detail page showing all images, full description, and any existing claims.
- **Edit Item:** The original poster can update item details or add more images.
- **Delete Item:** The original poster can remove their posting.

### Module 3: Claims Management Module
This module manages the complete lifecycle of a claim request.
- **Submit Claim:** Authenticated users can file a claim on a found item by providing a message, proof description, and an optional proof image upload.
- **My Claims:** Users can view the status of all their submitted claims (pending/approved/rejected).
- **Admin Claim Review:** Administrators can view all claims across the platform, inspect proof evidence, and approve or reject each claim.
- **Collection Location:** Upon claim approval, the admin sets the collection location where the item can be retrieved.

### Module 4: Admin Dashboard Module
Exclusively accessible to users with the 'admin' role.
- **Dashboard Overview:** Displays summary statistics: total users, posts, claims, pending claims, approved claims, lost items, and found items.
- **User Management:** View all users, toggle their roles (user ↔ admin), and activate/deactivate accounts.
- **Post Moderation:** View all item postings and toggle their status (active/inactive).
- **Claims Management:** View all claims and update their status (approve/reject).
- **Reports & Analytics:** View platform-wide statistics (item categories, top locations, resolution rate) and generate month-specific reports.

### Module 5: Notification Module
- Sends in-app notifications tied to user accounts.
- Users see an unread notification count displayed in the navigation bar.
- Notifications are marked as read upon user interaction.
- Current notifications include: welcome message on registration and claim-related updates.

### Module 6: User Profile Module
- Users can view and update their profile information (name and email).
- Users can view their activity statistics (number of posts made, number of claims submitted).
- Users can change their password securely from the profile page.

## 5.4 UML DIAGRAMS:

### 5.4.1 USE CASE DIAGRAM:

```
                    SVU LOST AND FOUND PORTAL

        ┌──────────────────────────────────────────────┐
        │                 SYSTEM BOUNDARY               │
        │                                              │
        │  [Register]      [Login]       [Logout]      │
        │                                              │
 [User]─┤  [Post Item]     [Browse Items] [View Item]  │
        │                                              │
        │  [Submit Claim]  [My Claims]   [My Posts]    │
        │                                              │
        │  [Edit Profile]  [Change Password]           │
        │                                              │
        └──────────────────────────────────────────────┘

        ┌──────────────────────────────────────────────┐
        │                 ADMIN BOUNDARY                │
        │                                              │
[Admin]─┤  [Admin Dashboard]  [Manage Users]           │
        │                                              │
        │  [Moderate Posts]   [Manage Claims]          │
        │                                              │
        │  [View Reports]     [Monthly Reports]        │
        │                                              │
        └──────────────────────────────────────────────┘
```

### 5.4.2 USE CASE DESCRIPTIONS:

| Use Case | Actor | Description |
|---|---|---|
| Register | User | Creates a new account with name, email, and password |
| Login | User/Admin | Authenticates and initiates a session |
| Logout | User/Admin | Terminates the current session |
| Post Item | User | Submits a new lost or found item report |
| Browse Items | User | Searches and filters active item listings |
| View Item Detail | User | Views full details and images of a specific item |
| Submit Claim | User | Files a claim with proof for a found item |
| My Claims | User | Views the status of own claims |
| My Posts | User | Views all own posted items |
| Edit Profile | User | Updates name, email, and password |
| Admin Dashboard | Admin | Views platform-wide statistics |
| Manage Users | Admin | Activates/deactivates users, toggles roles |
| Moderate Posts | Admin | Activates/deactivates item postings |
| Manage Claims | Admin | Approves or rejects claim requests |
| View Reports | Admin | Views analytics and monthly report data |

### 5.4.3 ACTIVITY DIAGRAM – ITEM CLAIM PROCESS:

```
[User Browses Items]
        │
        ▼
[User Views Item Detail]
        │
        ▼
[User Clicks "Claim This Item"]
        │
        ▼
[User Fills Claim Form]
(Message + Proof Description + Proof Image)
        │
        ▼
[System Validates Form]
        │
    ┌───┴───┐
    │Already│ YES → [Flash "Already Claimed"] → [Redirect]
    │Claimed│
    └───┬───┘
        │ NO
        ▼
[System Saves Claim (status=pending)]
[Item status → 'claimed']
        │
        ▼
[Admin Reviews Claim in Dashboard]
        │
    ┌───┴───────────┐
    │               │
  APPROVE        REJECT
    │               │
    ▼               ▼
[Status=approved] [Status=rejected]
[Set Collection    [Notify User
Location]          Claim Rejected]
    │
    ▼
[User Collects Item]
```

### 5.4.4 SEQUENCE DIAGRAM – POST AND CLAIM AN ITEM:

```
  User          Browser           Flask App         Database
   │                │                 │                 │
   │───Register────►│───POST /reg────►│───INSERT user──►│
   │                │◄── redirect ────│◄── success ─────│
   │───Login────────►│───POST /login──►│───SELECT user──►│
   │                │◄── redirect ────│◄── user row ────│
   │                │                 │                 │
   │──Post Item────►│─POST /post_item►│───INSERT item──►│
   │                │                 │──INSERT images─►│
   │                │◄──redirect ─────│◄──success───────│
   │                │                 │                 │
   │───Browse───────►│──GET /browse───►│──SELECT items──►│
   │                │◄── item list────│◄── rows ────────│
   │                │                 │                 │
   │──Claim Item────►│─POST /claim/id─►│──SELECT item───►│
   │                │                 │──INSERT claim──►│
   │                │                 │──UPDATE item───►│
   │                │◄──redirect──────│◄──success───────│
   │                │                 │                 │
   │                │  [Admin]        │                 │
   Admin───────────►│─POST /admin/    │──UPDATE claim──►│
               claim/id/update        │◄──success───────│
```

---

# CHAPTER 6: IMPLEMENTATION

## 6.1 TECHNOLOGIES USED:

### 6.1.1 Python

Python is the core programming language used for building the LAF portal. Python's simplicity, readability, and an extensive library ecosystem make it an ideal choice for rapid web application development.

### 6.1.2 Flask

Flask is a lightweight micro web framework written in Python. It provides routing, request handling, and template rendering without imposing a rigid application structure. Flask is well-suited for projects of this scope. It uses Jinja2 as its built-in templating engine, enabling server-side rendering with template inheritance.

### 6.1.3 Flask-Login

Flask-Login is an extension that provides user session management for Flask applications. It handles common tasks like logging users in and out, protecting routes that require authentication (`@login_required`), and storing the current user in the session.

### 6.1.4 Flask-WTF

Flask-WTF integrates WTForms with Flask and adds CSRF (Cross-Site Request Forgery) protection across all POST forms by automatically generating and validating CSRF tokens.

### 6.1.5 Werkzeug

Werkzeug is the underlying WSGI utility library used by Flask. In this project, it is used for:
- **Password Hashing:** `generate_password_hash()` and `check_password_hash()` for secure credential storage.
- **Secure File Handling:** `secure_filename()` for sanitizing uploaded file names.

### 6.1.6 SQLite3

SQLite3 is an embedded relational database management system. It is part of the Python standard library and requires no external server. All application data is stored in a single file `database.db`. Parameterized queries are used throughout to prevent SQL injection.

### 6.1.7 Bootstrap 5

Bootstrap 5 is a popular front-end framework providing a responsive grid system and pre-built UI components. It is loaded via CDN and used for the main layout, navigation bar, cards, forms, buttons, modals, and tables.

### 6.1.8 Font Awesome 6

Font Awesome is an icon library loaded via CDN and used throughout the interface for action icons (add, edit, delete, claim, search, etc.) to improve visual clarity and user experience.

## 6.2 MODULE IMPLEMENTATION:

### 6.2.1 Authentication Implementation

```python
# User registration
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        password = request.form.get('password')
        hashed_password = generate_password_hash(password)
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('INSERT INTO users (name, email, password) VALUES (?, ?, ?)',
                      (name, email, hashed_password))
        conn.commit()
        conn.close()
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
```

### 6.2.2 Item Posting with Multiple Image Upload

```python
@app.route('/post_item', methods=['GET', 'POST'])
@login_required
def post_item():
    if request.method == 'POST':
        # Save item to database
        cursor.execute('''
            INSERT INTO items (user_id, name, description, date, location, category, type)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (current_user.id, name, description, date, location, category, item_type))
        item_id = cursor.lastrowid

        # Handle multiple image uploads
        if 'images' in request.files:
            files = request.files.getlist('images')
            for file in files:
                if file and allowed_file(file.filename):
                    filename = secure_filename(file.filename)
                    filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}_{filename}"
                    file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                    conn.execute('INSERT INTO item_images (item_id, filename) VALUES (?, ?)',
                                (item_id, filename))
```

### 6.2.3 Claims Management

```python
@app.route('/claim/<int:item_id>', methods=['POST'])
@login_required
def claim_item(item_id):
    message = request.form.get('message', '')
    proof_description = request.form.get('proof_description', '')
    # Check for existing claim
    existing_claim = conn.execute(
        'SELECT * FROM claims WHERE item_id = ? AND user_id = ?',
        (item_id, current_user.id)).fetchone()
    if not existing_claim:
        conn.execute(
            'INSERT INTO claims (item_id, user_id, message, proof_image, proof_description) \
             VALUES (?, ?, ?, ?, ?)',
            (item_id, current_user.id, message, proof_image_path, proof_description))
        conn.execute('UPDATE items SET status = ? WHERE id = ?', ('claimed', item_id))
        conn.commit()
```

---

# CHAPTER 7: TESTING

## 7.1 TYPES OF TESTING:

### 7.1.1 Black Box Testing

Black Box Testing examines the functionality of the application without knowledge of internal implementation. Test cases are designed purely based on input values and expected outputs.

### 7.1.2 White Box Testing

White Box Testing, also known as structural testing, examines the internal logic and flow of the code. Routes, conditions, database queries, and security validations were tested directly.

### 7.1.3 Integration Testing

Integration Testing verifies that different modules of the application work together correctly. For example, the registration flow was tested end-to-end from form submission through the database write to the redirect.

## 7.2 TEST CASES:

### Test Module: User Authentication

| Test Case ID | Test Description | Input | Expected Output | Actual Output | Status |
|---|---|---|---|---|---|
| TC-01 | Register with valid data | Name, valid email, password | Redirect to login, success flash | Redirect to login, success flash | Pass |
| TC-02 | Register with duplicate email | Existing email | "Email already registered!" flash | "Email already registered!" flash | Pass |
| TC-03 | Login with valid credentials | Correct email & password | Redirect to index, welcome flash | Redirect to index, welcome flash | Pass |
| TC-04 | Login with wrong password | Correct email, wrong password | "Invalid email or password!" flash | "Invalid email or password!" flash | Pass |
| TC-05 | Access protected route without login | Anonymous user visits /post_item | Redirect to /login | Redirect to /login | Pass |
| TC-06 | Admin accesses admin dashboard | Admin login | Admin dashboard loads | Admin dashboard loads | Pass |
| TC-07 | User tries to access admin route | User login, visits /admin | "Access denied" flash, redirect | "Access denied" flash, redirect | Pass |

### Test Module: Item Management

| Test Case ID | Test Description | Input | Expected Output | Actual Output | Status |
|---|---|---|---|---|---|
| TC-08 | Post a lost item with image | Valid item form + image | Item saved, redirect to browse | Item saved, redirect to browse | Pass |
| TC-09 | Post item without required fields | Empty name field | Form validation error | Form validation displayed | Pass |
| TC-10 | Browse with keyword filter | Search = "bag" | Items containing "bag" returned | Matching items displayed | Pass |
| TC-11 | Browse with category filter | Category = "Electronics" | Only electronics items returned | Only electronics displayed | Pass |
| TC-12 | Edit item by owner | Valid form data | Item updated successfully | Item updated successfully | Pass |
| TC-13 | Edit item by non-owner | Different user ID | "Not authorized" flash | "Not authorized" flash | Pass |
| TC-14 | Upload invalid file type | .exe file | Upload rejected silently | Upload skipped, item saved | Pass |

### Test Module: Claims System

| Test Case ID | Test Description | Input | Expected Output | Actual Output | Status |
|---|---|---|---|---|---|
| TC-15 | Submit a valid claim | Message + proof description | Claim saved (pending), item→claimed | Claim saved, item status updated | Pass |
| TC-16 | Submit duplicate claim | Same user, same item | "Already claimed" flash | "Already claimed" flash | Pass |
| TC-17 | Admin approves a claim | Admin clicks Approve | Claim status → approved | Claim status updated to approved | Pass |
| TC-18 | Admin rejects a claim | Admin clicks Reject | Claim status → rejected | Claim status updated to rejected | Pass |
| TC-19 | Claim inactive item | Item status = inactive | "Cannot be claimed" flash | "Cannot be claimed" flash | Pass |

### Test Module: Admin Functions

| Test Case ID | Test Description | Input | Expected Output | Actual Output | Status |
|---|---|---|---|---|---|
| TC-20 | Admin dashboard statistics | Admin login | Correct count statistics | Correct counts displayed | Pass |
| TC-21 | Toggle user active status | Admin deactivates a user | User cannot log in | Login fails for deactivated user | Pass |
| TC-22 | Generate monthly report | Select a month | Items and claims for that month | Correct data for month rendered | Pass |
| TC-23 | Moderate post (inactive) | Admin toggles post inactive | Post hidden from browse | Post no longer visible | Pass |

---

# CHAPTER 8: CONCLUSION AND FUTURE SCOPE

## 8.1 CONCLUSION:

The **SVU Lost and Found Portal (LAF)** has been successfully designed, developed, and tested as a fully functional web-based application for Sri Venkateswara University campus. The system effectively replaces the inefficient manual process of managing lost and found items with a structured, transparent, and accessible digital platform.

The portal achieves all its stated objectives:
- It provides a centralized, searchable database of all lost and found item reports.
- It implements a secure, role-based authentication system for users and administrators.
- It supports structured claims with proof submission and an admin-controlled approval workflow.
- It provides analytical dashboards and monthly report capabilities for administrative oversight.
- It enforces security best practices including CSRF protection, password hashing, and SQL parameterization.

The application is responsive and works seamlessly across desktop and mobile browsers. It has been thoroughly tested through black box and integration test cases, all of which passed successfully.

The LAF system demonstrates how a lightweight, well-structured framework (Flask + SQLite) can deliver a complete, production-quality solution without unnecessary complexity. It is a practical and valuable tool for the SVU campus community and provides a strong foundation for future enhancements.

## 8.2 FUTURE SCOPE:

The LAF portal can be enhanced in the following ways in future iterations:

1. **Email Notifications:** Integrate an SMTP-based email service (e.g., SendGrid) to notify users about claim status changes and new item postings matching their interests.
2. **Push Notifications:** Implement browser push notifications using the Web Push API for real-time alerts.
3. **Advanced Search with AI Matching:** Implement image similarity matching using OpenCV or a pretrained CNN model to automatically match lost and found items based on uploaded images.
4. **Chat Between Users:** Add a secure in-portal messaging system so that claimants and reporters can communicate directly.
5. **QR Code Labels:** Generate QR code labels for found physical items deposited at the admin office, linking directly to the item's portal page.
6. **Mobile Application:** Develop a companion Android/iOS application using React Native or Flutter for better mobile accessibility.
7. **Multi-Campus Support:** Extend the system to support multiple campuses or departments with isolated portals and a unified super-admin panel.
8. **Integration with University SSO:** Integrate with SVU's existing student/staff identity management system for automatic account verification.
9. **PostgreSQL Migration:** Migrate the database from SQLite to PostgreSQL for improved scalability and concurrent write performance.
10. **Item Expiry and Archiving:** Automatically archive items that have been active for more than 90 days with email reminders sent to the original poster.

---

## REFERENCES

1. Grinberg, M. (2018). *Flask Web Development: Developing Web Applications with Python* (2nd ed.). O'Reilly Media.
2. Flask Documentation. (2024). Flask 3.0 — Official Documentation. Retrieved from https://flask.palletsprojects.com/
3. SQLite Documentation. (2024). SQLite — Small. Fast. Reliable. Retrieved from https://www.sqlite.org/docs.html
4. Flask-Login Documentation. (2024). Flask-Login — User Session Management for Flask. Retrieved from https://flask-login.readthedocs.io/
5. Bootstrap. (2024). Bootstrap 5 — The most popular HTML, CSS, and JS framework. Retrieved from https://getbootstrap.com/
6. Werkzeug Documentation. (2024). Werkzeug — The WSGI Utility Library. Retrieved from https://werkzeug.palletsprojects.com/
7. OWASP Foundation. (2024). OWASP Top Ten Web Application Security Risks. Retrieved from https://owasp.org/www-project-top-ten/
8. Font Awesome. (2024). Font Awesome 6.4 Icon Library. Retrieved from https://fontawesome.com/
9. Pressman, R. S. (2014). *Software Engineering: A Practitioner's Approach* (8th ed.). McGraw-Hill Education.
10. Sommerville, I. (2016). *Software Engineering* (10th ed.). Pearson Education.
