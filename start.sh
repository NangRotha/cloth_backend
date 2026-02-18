#!/bin/bash

# Set environment to production
export ENVIRONMENT=production

# Run database migrations (if you have Alembic)
# python -m alembic upgrade head

# Create database tables
python -c "from app.database import engine, Base; Base.metadata.create_all(bind=engine)"

# Start the FastAPI application
uvicorn app.main:app --host 0.0.0.0 --port $PORT
