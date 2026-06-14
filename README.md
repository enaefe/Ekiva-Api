# EKIVA — African Digital Marketplace API

EKIVA is a mobile-first social commerce platform designed for African markets. It connects vendors and buyers through a public social feed, product listings, and a vendor management system — built with speed, scalability, and local market context in mind.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Auth | JWT (OAuth2 Bearer) |
| Image Uploads | Multi-image upload support |
| API Docs | Swagger UI / ReDoc |

---

## Features

- **Vendor Management** — Register and manage vendor profiles
- **Product CRUD** — Create, read, update, and delete product listings
- **Multi-Image Upload** — Attach multiple images per product listing
- **Public Social Feed** — Browse products and vendor activity publicly
- **JWT Authentication** — Secure token-based auth for protected routes
- **Hash Key Order Engine** *(planned)* — Unique order identification system

---

## Project Structure

```
ekiva/
├── app/
│   ├── main.py
│   ├── models/
│   ├── schemas/
│   ├── routers/
│   ├── services/
│   └── core/
│       ├── config.py
│       └── security.py
├── alembic/
├── requirements.txt
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- PostgreSQL
- Git

### Installation

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/ekiva.git
cd ekiva

# Create and activate virtual environment
python -m venv .venv
source .venv/Scripts/activate  # Windows (Git Bash)
# or
source .venv/bin/activate       # Mac/Linux

# Install dependencies
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the root directory:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/ekiva
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Run Migrations

```bash
PYTHONPATH=. alembic upgrade head
```

### Start the Server

```bash
uvicorn app.main:app --reload
```

API docs available at: `http://localhost:8000/docs`

---

## API Overview

| Method | Endpoint | Description |
|---|---|---|
| POST | `/auth/register` | Register a new user |
| POST | `/auth/login` | Get access token |
| GET | `/vendors/` | List all vendors |
| POST | `/vendors/` | Create vendor profile |
| GET | `/products/` | Browse all products (public feed) |
| POST | `/products/` | Create a product listing |
| PUT | `/products/{id}` | Update a product |
| DELETE | `/products/{id}` | Delete a product |
| POST | `/products/{id}/images` | Upload product images |

---

## Roadmap

- [ ] Hash Key Order Engine
- [ ] Buyer-Vendor messaging
- [ ] Payment integration (Paystack / Flutterwave)
- [ ] Mobile app (React Native)
- [ ] Search and filter by category/location

---

## Author

**Enaefe Caleb Ajiri**
Backend Engineer | Software Engineer
[GitHub](https://github.com/enaefe) · [Email](mailto:enaajiri@gmail.com)