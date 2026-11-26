# 🍱 ShareBite – Food Saving Platform

Donors post surplus food → volunteers pick it up → it is delivered to people in need → admin monitors everything.
Stack: **React (Vite) · Django REST Framework · MySQL · Git/GitHub**.

```
sharebite/
├── backend/            Django + DRF API
│   ├── config/         settings, urls, wsgi
│   └── food/           models, serializers, permissions, views, urls, admin, tests, migrations
├── frontend/           React app
│   └── src/            components/, services/api.js, App.jsx, App.css
├── .env.example
└── README.md
```

## Run (3 steps)

### 1. Database
```sql
CREATE DATABASE foodsavedb CHARACTER SET utf8mb4;
```
(No MySQL handy? Set `USE_SQLITE=1` in `backend/.env` to try it instantly.)

### 2. Backend  (http://localhost:8000)
```bash
cd backend
python -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                # then put your MySQL password in .env
python manage.py migrate
python manage.py createsuperuser    # this account becomes the ADMIN
python manage.py test               # optional: run tests
python manage.py runserver
```

### 3. Frontend  (http://localhost:5173)
```bash
cd frontend
npm install
npm run dev
```

## API
| Method | URL | Who |
|---|---|---|
| POST | /api/register/, /api/login/ | anyone |
| GET/POST | /api/donations/ | donor creates; list is filtered per role |
| DELETE | /api/donations/{id}/ | donor (own) / admin |
| POST | /api/donations/{id}/accept/ | volunteer |
| POST | /api/donations/{id}/deliver/ | volunteer who accepted |
| GET | /api/stats/ | admin |

## Demo
1. Register `ravi` (Donor) → post a donation.
2. Register `anu` (Volunteer) → Accept → Delivered (enter e.g. "Hope Orphanage").
3. Log in as the superuser → see platform stats. Admin panel: /admin/

## Git
```bash
git init && git add . && git commit -m "ShareBite initial commit"
git branch -M main
git remote add origin https://github.com/<you>/sharebite.git && git push -u origin main
```
