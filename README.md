
## Campus Live Dashboard

A modern online voting and live status dashboard built with **Flask**, **HTML/CSS**, **JavaScript**, and **Supabase** (Postgres) for the backend database. 🚀

---
### **Prerequisites**

- Python 3.11.x or higher installed

---

## **Project Folder Structure**
```
campus-live-dashboard/
│
├── static/
│   ├── css/
│   │   └── style.css        # Main stylesheet
│   ├── js/
│   │   └── script.js        # Client-side JavaScript
│
├── templates/
│   ├── base.html            # Main base template (nav, structure)
│   ├── index.html           # Homepage (post feed, update forms)
│   ├── about.html           # About section
│   ├── login.html           # Login form
│   ├── register.html        # Signup page
│   ├── profile.html         # User profile/info
│   ├── admin.html           # Admin dashboard (future extension)
│   └── create_post.html     # Posting new resources
│
├── app.py                   # Main Flask application (routes, logic)
├── config.py                # Configuration for secrets and Supabase keys
├── requirements.txt         # Python package requirements
```

---

## **Running the Application Locally**

### 1. **Clone and move to working directory**
```bash
cd campus-live-dashboard
```
### 2. **Install virtualenv if needed**
```bash
pip install virtualenv
```
### 3. **Create & activate your virtual environment**
```bash
virtualenv env
# For Windows
.\env\Scripts\activate
# For Mac/Linux
source env/bin/activate
```
### 4. **Install all dependencies**
```bash
pip install -r requirements.txt
```
### 5. **Start Flask**
```bash
python app.py
```


---
Looking for more info?  
- **Supabase Docs:** [https://supabase.com/docs](https://supabase.com/docs)
- **Flask Docs:** [https://flask.palletsprojects.com/](https://flask.palletsprojects.com/)

---

