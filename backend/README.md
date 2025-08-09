# Create simple API
python manage.py startapp api

# Migrate
python manage.py makemigrations api
python manage.py migrate api

# Run app
uvicorn backend.asgi:application --reload

### TEST API:
# Start app
source env/bin/activate
uvicorn backend.asgi:application --reload

# Create user
python manage.py createsuperuser

# Get authentication token (replace with your actual login endpoint)
curl -X POST http://localhost:8000/api/auth/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "123456"}'

# Create a booking
curl -X POST http://localhost:8000/api/bookings/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Token YOUR_TOKEN" \
  -d '{
    "checkin_date": "2024-08-15T14:00:00Z",
    "checkout_date": "2024-08-18T11:00:00Z",
    "deposit": 200000,
    "price": 1500000,
    "rooms": [1, 2]
  }'

# Get notifications for admin
curl -X GET http://localhost:8000/api/notifications/ \
  -H "Authorization: Token 349d47ccf18e8567035db6781b65cf1a7a235905"


# Save library
pip freeze > requirements.txt
