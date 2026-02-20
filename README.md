# 🌿 ONAF — Open Network for Agriculture and Farming

> An open-source, decentralized digital commerce platform connecting farmers, buyers, retailers, and government schemes through an interoperable network.

---

## 📌 Table of Contents
- [About](#about)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Admin Login](#admin-login)
- [Web UI Pages](#web-ui-pages)
- [REST API Endpoints](#rest-api-endpoints)
- [Environment Variables](#environment-variables)
- [Future Roadmap](#future-roadmap)

---

## About

ONAF (Open Network for Agriculture and Farming) is inspired by India's **ONDC protocol**. It enables interoperability between:
- 🌾 **Farmers** — list produce, manage inventory, access fair pricing
- 🛒 **Buyers & Retailers** — search and order directly from farmers
- 🏛️ **Government Schemes** — automatic eligibility-matching for subsidies
- 💰 **Payments** — escrow-based settlements via Razorpay

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Django 6 |
| API | Django REST Framework + Simple JWT |
| Database | SQLite (dev) / PostgreSQL (prod) |
| Cache | Redis |
| Payments | Razorpay |
| Storage | AWS S3 |
| API Docs | drf-spectacular (Swagger UI + ReDoc) |
| Frontend | Django Templates + Vanilla CSS |
| Deployment | Docker + AWS |

---

## Project Structure

```
agriondc_backend/
├── config/              # Django settings, URLs, WSGI
├── apps/
│   ├── users/           # Custom User model (phone-based auth)
│   ├── farmers/         # Farmer profiles & KYC
│   ├── products/        # Product catalog & inventory
│   ├── orders/          # Orders & order items
│   ├── payments/        # Razorpay integration
│   ├── schemes/         # Government schemes & eligibility
│   ├── innovation/      # AgTech innovation hub
│   └── api_gateway/     # Web UI views & ONDC adapter
├── services/            # Business logic layer
│   ├── order_service.py
│   ├── payment_service.py
│   └── ondc_service.py
├── templates/           # Django HTML templates
├── static/              # CSS, JS, images
├── venv/                # Python virtual environment
└── manage.py
```

---

## Getting Started

### 1. Navigate to the backend folder
```bash
cd agriondc_backend
```

### 2. Activate virtual environment
```bash
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

### 3. Run database migrations
```bash
python manage.py migrate
```

### 4. Start the development server
```bash
python manage.py runserver
```

### 5. Open in browser
```
http://127.0.0.1:8000/
```

---

## Admin Login

| URL | `http://127.0.0.1:8000/admin/` |
|---|---|
| Username | `admin` |
| Password | `123456789` |

> ⚠️ Change the password after first login in production.

---

## Web UI Pages

| URL | Page | Access |
|-----|------|--------|
| `/` | Landing / Home | Public |
| `/auth/register/` | Register (Farmer / Buyer) | Public |
| `/auth/login/` | Login | Public |
| `/auth/logout/` | Logout | Logged-in |
| `/dashboard/` | Dashboard overview | Logged-in |
| `/products/` | Marketplace catalog | Public |
| `/products/add/` | List new yield | Farmers |
| `/products/mine/` | My listings | Farmers |
| `/orders/` | My orders | Logged-in |
| `/orders/place/` | Place order (POST) | Logged-in |
| `/schemes/` | Government schemes list | Public |
| `/schemes/check/` | Eligibility checker | Public |
| `/admin/` | Django Admin panel | Admin |
| `/api/schema/swagger-ui/` | Interactive API docs | Public |

---

## REST API Endpoints

### Auth
```
POST   /api/v1/auth/register/        Register new user
POST   /api/v1/auth/token/           Get JWT access + refresh tokens
POST   /api/v1/auth/token/refresh/   Refresh access token
```

### Products
```
GET    /api/v1/products/catalog/          List all products
POST   /api/v1/products/catalog/          Create product (Farmer)
GET    /api/v1/products/catalog/<id>/     Get single product
PATCH  /api/v1/products/catalog/<id>/     Update product
DELETE /api/v1/products/catalog/<id>/     Delete product
```

### Orders
```
GET  /api/v1/orders/       List my orders
POST /api/v1/orders/       Place new order
GET  /api/v1/orders/<id>/  Get order details
```

### Payments
```
GET  /api/v1/payments/         List my payments
POST /api/v1/payments/verify/  Verify Razorpay signature
```

### Government Schemes
```
GET  /api/v1/schemes/registry/                   List all schemes
POST /api/v1/schemes/registry/check-eligibility/ Check eligibility
```

---

## Environment Variables

For production, set the following in a `.env` file:

```env
SECRET_KEY=your-django-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com

# Database
DB_ENGINE=django.db.backends.postgresql
DB_NAME=onaf_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432

# Razorpay
RAZORPAY_KEY_ID=rzp_live_...
RAZORPAY_KEY_SECRET=your-secret

# AWS S3
AWS_ACCESS_KEY_ID=...
AWS_SECRET_ACCESS_KEY=...
AWS_STORAGE_BUCKET_NAME=onaf-media
```

---

## Future Roadmap

| Phase | Feature |
|---|---|
| Phase 1 (MVP) | ✅ Core commerce, JWT auth, Razorpay, Admin |
| Phase 2 | Logistics partner integrations, State Gov API |
| Phase 3 | AI yield price predictions, IoT sensors, ONDC BPP/BAP |

---

## License

This project is open-source under the **MIT License**. Contributions welcome!
