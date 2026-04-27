# Personal Finance Tracker API

A FastAPI-based REST API for tracking personal finances, featuring JWT authentication, category budgets, transaction recording, and analytics.

## Prerequisites

- Python 3.10+
- PostgreSQL
- Virtual Environment

## Setup Instructions

1. **Clone the repository and CD into it**

2. **Create a virtual environment and load it**:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the Environment**:
   - Create a postgres database named `finance_tracker`.
   - cp .env.example .env
   - The `.env` file is already created, make sure the `DATABASE_URL` matches your local setup.
   - Example Database URL: `postgresql+asyncpg://postgres:postgres@localhost:5432/finance_tracker`

5. **Run Alembic Migrations**:
   - Make sure your database is running.
   - Execute the initial migration generation and upgrade.
   ```bash
   alembic revision --autogenerate -m "Initial commit"
   alembic upgrade head
   ```

6. **Start the API Server**:
   ```bash
   uvicorn app.main:app --reload
   ```

## Documentation

Once the server is running, you can access the automatically generated interactive API documentation (Swagger UI) at:
[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### Available Endpoints

- **Auth**
  - `POST /auth/register`: Register a new user
  - `POST /auth/login`: Login to receive JWT token

- **Categories**
  - `POST /categories/`: Create a category
  - `GET /categories/`: Retrieve all categories for the logged-in user
  - `GET /categories/{id}`: Retrieve a single category
  - `PUT /categories/{id}`: Update a category
  - `DELETE /categories/{id}`: Delete a category

- **Transactions**
  - `POST /transactions/`: Create a transaction
  - `GET /transactions/`: Retrieve all transactions (supports string filtering: `?type=income&start_date=2024-01-01`)
  - `GET /transactions/{id}`: Retrieve a single transaction
  - `PUT /transactions/{id}`: Update a transaction
  - `DELETE /transactions/{id}`: Delete a transaction

- **Analytics**
  - `GET /analytics/summary?month=YYYY-MM`: View income, expenses, net balance, and breakdown for a target month
  - `GET /analytics/budget-status`: Check current month expenses against defined category budgets
