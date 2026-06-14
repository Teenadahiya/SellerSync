# SellerSync

> The operating system for Instagram small sellers — unified inbox, inventory, orders, and AI business coach in one place.

## What is SellerSync?

Instagram sellers face a daily chaos of DMs, manual order tracking, inventory blindness, and lost customers. SellerSync solves all of this in one dashboard.

**Core problems we solve:**
- DM chaos — 100s of messages, orders getting lost
- Inventory blindness — overselling, forgotten stock counts
- Manual orders — no centralised dashboard
- Lost follow-ups — buyers disappear, sellers forget to reply
- No repeat buyer tracking — losing loyal customers

## Features (Current)

- Seller signup and login with secure authentication
- Dashboard with sales stats and recent orders
- Inventory management with low stock alerts
- Order pipeline — New to Delivered
- Customer profiles with order history
- Unified inbox (Instagram + WhatsApp) — coming soon
- AI Business Coach — coming soon

## Tech Stack

- **Backend:** Python 3, Flask, SQLAlchemy
- **Frontend:** HTML, CSS, Bootstrap 5, Jinja2
- **Database:** SQLite (development), PostgreSQL (production)
- **Auth:** Flask-Login with hashed passwords
- **Integrations:** Instagram Graph API (Phase 2), WhatsApp Business API (Phase 2)

## Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/Teenadahiya/SellerSync.git
cd SellerSync
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install Flask Flask-SQLAlchemy Flask-Login Flask-WTF python-dotenv WTForms email-validator
```

### 4. Setup environment
```bash
copy .env.example .env
```
Open `.env` and set your `SECRET_KEY`.

### 5. Run
```bash
python run.py
```

Open `http://localhost:5000` and create your seller account.

## Project Structure
SellerSync/

├── app/

│   ├── models/          # Database models

│   │   ├── seller.py    # Seller (user) model

│   │   ├── product.py   # Product + inventory

│   │   ├── order.py     # Orders

│   │   ├── customer.py  # Customer CRM

│   │   └── message.py   # DM messages

│   ├── routes/          # Flask blueprints

│   │   ├── auth.py      # Signup, login, logout

│   │   ├── dashboard.py # Main dashboard

│   │   ├── inventory.py # Product management

│   │   ├── orders.py    # Order pipeline

│   │   ├── customers.py # Customer profiles

│   │   └── inbox.py     # Unified DM inbox

│   └── templates/       # HTML templates

├── config.py

├── run.py

└── requirements.txt

## Build Roadmap

- [x] Week 1 — Project setup + seller auth + dashboard
- [ ] Week 2 — Inventory management
- [ ] Week 3 — Order pipeline
- [ ] Week 4 — Instagram OAuth
- [ ] Week 5 — Unified DM inbox
- [ ] Week 6 — Customer profiles
- [ ] Week 7 — Analytics dashboard
- [ ] Week 8 — Subscription + payments
- [ ] Week 9 — WhatsApp integration
- [ ] Week 10-12 — AI Business Coach

## Target Users

Instagram small sellers in India with 1K-100K followers who sell fashion, jewellery, home decor, and lifestyle products directly through DMs.

## Built By

Teena Dahiya — BTech CS student at JECRC, Jaipur
GitHub: [@Teenadahiya](https://github.com/Teenadahiya)

---

*Currently in active development. Day 1 shipped June 2026.*
