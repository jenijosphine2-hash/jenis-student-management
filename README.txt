JENI'S PVT LTD — ONLINE STUDENT MANAGEMENT SYSTEM
=================================================

This is the browser-based version of the desktop mini-project.
It uses Python Flask, HTML/CSS and SQLite.

FEATURES
- Register students and automatically assign an ID
- Store contact details, course, joining date and fee status
- Search, edit and delete student records
- Responsive layout for computer and mobile browsers

RUN LOCALLY
1. Install Python 3.10+.
2. Open a terminal in this folder.
3. Run: python -m venv .venv
4. Activate it:
   Windows: .venv\Scripts\activate
   macOS/Linux: source .venv/bin/activate
5. Run: pip install -r requirements.txt
6. Run: python app.py
7. Open http://127.0.0.1:5000 in your browser.

PUBLISH ONLINE
This project includes render.yaml for deployment to Render.
1. Create a GitHub account and a new repository.
2. Upload all files and the templates folder from this ZIP.
3. Sign in to Render and choose New > Blueprint.
4. Connect the GitHub repository and deploy.
5. Render creates a web address for the app.
The included configuration requests a persistent disk for the SQLite database.
Check current Render pricing and account requirements before deploying.

IMPORTANT
- This package is prepared for deployment; it is not already hosted online.
- Do not use real student personal data until you add authentication,
  role permissions, secure configuration and a privacy policy.
- The default secret key is for local testing only. Render config generates one.
- Back up the database regularly.
