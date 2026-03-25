# Hotel Booking API Service

A REST API for handling hotel bookings, developed with Django Rest Framework according to the requirements of the Cloud and Web Services assignment.

## Tech Stack
- Django 4.2+
- Django REST Framework (DRF)
- Python 3.9+
- SQLite (Mock data via local DB usage)
- drf-spectacular (Swagger OpenAPI definition)

## Getting Started

Follow these steps to explore and test the endpoints directly:

1. **Activate Environment and Install Dependables**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install django djangorestframework drf-spectacular
   ```
2. **Apply Migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
3. **Populate initial Dummy Hotels**:
   ```bash
   python populate_database.py
   ```
4. **Boot Server:**
   ```bash
   python manage.py runserver 8000
   ```
   Navigate to Swagger Web Portal provided securely at: `http://localhost:8000/openapi/ui/`

## Available Endpoints

### `GET /getListOfHotels`
Retrieves our local library of hotel properties. Optionally, pass `checkin` and `checkout` dates to exclude fully reserved properties during that timeline.

**Example Request:** 
```bash
curl "http://localhost:8000/getListOfHotels?checkin=2026-06-01&checkout=2026-06-10"
```

### `POST /reservationConfirmation`
Create an actual reservation in the SQLite schema mapping an array of guests to that reservation using foreign keys. Automatically triggers validation algorithms preventing invalid periods. 

**Example Payload:**
```json
{
    "hotel_name": "Oceanview Resort",
    "checkin": "2026-06-01",
    "checkout": "2026-06-10",
    "guests_list": [
        { "guest_name": "Soundarya Venkataraman", "gender": "Female" },
        { "guest_name": "Co-guest A", "gender": "Female" }
    ]
}
```

**Example Curl command:**
```bash
curl -X POST http://localhost:8000/reservationConfirmation \
-H "Content-Type: application/json" \
-d '{
    "hotel_name": "Oceanview Resort",
    "checkin": "2026-06-01",
    "checkout": "2026-06-10",
    "guests_list": [
        { "guest_name": "Soundarya Venkataraman", "gender": "Female" },
        { "guest_name": "Co-guest A", "gender": "Female" }
    ]
}'
```

**Valid Output Format:**
```json
{
    "confirmation_number": "XH201LA85Q"
}
```
All details successfully committed to database under proper foreign-key mappings.
