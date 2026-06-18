# NayePankh Foundation Management System
### Full-Stack Web Development Internship Project

Professional full-stack NGO Management System designed and built for NayePankh Foundation.

---

## 🚀 Key Framework Features Implemented

1. **User Authentication & Role Management:** Secure signup and login systems backed by `Flask-Login` sessions, password verification using `Werkzeug` cryptographic hash techniques, and role checks (`@admin_required` decorators).
2. **Volunteer Registry Systems:** Self-registration form for interested on-field volunteers. Admin workspace supports reviewing pending applications, executing approvals/rejections, editing record coordinates, or deleting entries (CRUD).
3. **Campaign Events Workspace:** Dynamic event hubs where guests explore upcoming drives. Users can self-register to secure seat allocations at high-contrast campaigns. Admin CRUD panel enables campaign scheduling.
4. **Editorial Diaries (Blog):** Full editorial feed showing journals written onsite. Admins can publish, edit, or destroy existing dispatches.
5. **Visitor Contacts (Helpdesk):** Public inquiries form with database recording, inbox ticket tables and reply logging templates for administrations.
6. **Simulated Donations Tracker:** Secure simulated checkout logs with instant Sections 80G tax clearance receipt notifications.

---

## 🛠️ Technology Stack

* **Core Framework:** Python Flask v3.0+
* **Database & Persistence:** SQLite (locally stored in `database/nayepankh.db`)
* **ORM Schema mapper:** SQLAlchemy (object-oriented model models)
* **Authentication Security:** Flask-Login & Werkzeug Password Hashing
* **Responsive Visual Panels:** Bootstrap v5.3 & Bootstrap Icons
* **Deployment Webserver:** Gunicorn

---

## 📂 Project Directory Structure

```
NayePankhFoundation/
│
├── app.py                  # Primary routing & main server entry point
├── models.py               # SQLAlchemy database models
├── config.py               # Secret keys & SQLite configuration
├── requirements.txt        # PIP dependencies index
│
├── static/                 # Static styles & scripting assets
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
│
├── templates/              # Public Jinja2 view layouts
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── programs.html
│   ├── events.html
│   ├── event_details.html
│   ├── register_volunteer.html
│   ├── blog.html
│   ├── blog_details.html
│   ├── contact.html
│   ├── donate.html
│   ├── login.html
│   └── register.html
│
└── templates/admin/        # Secure Administration interfaces
    ├── dashboard.html
    ├── volunteers.html
    ├── events.html
    ├── blog.html
    ├── donations.html
    └── messages.html
```

---

## 💻 Local Setup & Fast Execution

1. **Extract and Navigate to Directory:**
   ```bash
   cd NayePankhFoundation
   ```

2. **Establish virtual environments (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install standard python library dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Boot the Flask developmental engine:**
   ```bash
   python app.py
   ```
   *Heads up:* On bootup, where the datastore is found to be empty, the server automatically executes structural migrations (`db.create_all()`) and populates realistic mock data and diagnostic logins instantly!

5. **Open Browser:**
   Visit `http://localhost:5000` to interact with the system!

---

## 🔐 Administrative Logins (Demo keys)

* **Admin Access:**
  * **Email:** `admin@nayepankh.com`
  * **Password:** `admin123`
* **Volunteer Logins:**
  * **Email:** `volunteer@nayepankh.com`
  * **Password:** `vol123`

---

## ☁️ Deployment Instructions

### 1. Render Deployment (`render.com`)
1. Create a **New Web Service** inside Render.
2. Link your Git repository containing this project folder.
3. Establish environment settings:
   * **Runtime:** `Python`
   * **Build Command:** `pip install -r requirements.txt`
   * **Start Command:** `gunicorn app:app`
4. Set optional Environment secret:
   * Key: `SECRET_KEY`, Value: `<custom_secret_key>`

### 2. PythonAnywhere Deployment
1. Upload this codebase folder to your PythonAnywhere files section.
2. In the **Web tab**, select **Add a new web app**, choose **Manual Configuration**, and pick **Python 3.10+**.
3. Create a python virtualenv inside bash console, and run `pip install -r requirements.txt`.
4. Configure the WSGI configuration file under active settings:
   ```python
   import sys
   path = '/home/<your_username>/NayePankhFoundation'
   if path not in sys.path:
       sys.path.insert(0, path)
   from app import app as application
   ```
5. Reload Web App!
