# Hotel Booking Service API (Assignment Submission)

This repository contains a fully functional REST API system developed for managing hotel bookings, built using **Django** and the **Django REST Framework (DRF)**. It is designed to fulfill all requirements for the Cloud and Web Services assignment, focusing heavily on proper SDLC logic, robust error handling, standard API documentation, and persistence mechanism linking.

## Architecture and Persistence
- **Framework:** Python, Django 4.2+, Django REST Framework (DRF)
- **Data Persistence Strategy:** The application uses SQLite3 to store relational data locally. 
- **Models Implemented**:
  1. `Hotel`: Represents the inventory of properties.
  2. `Reservation`: Handles date math, auto-generates randomized 10-character confirmation IDs on save, and validates booking timelines.
  3. **Guest ForeignKey Binding**: The `Guest` model contains a cascading foreign link directly into `Reservation`. A single nested POST accurately splits into `Reservation` row insertions and multiple `Guest` row insertions in the same transaction.

## Installation & Deployment Instructions

### Prerequisites
- Python 3.9+ 
- Git installed on your operating system

### Steps to Run locally
1. **Pull and Prepare the Environment**
   ```bash
   git clone <repository-url>
   cd HotelBookingService
   python3 -m venv venv
   source venv/bin/activate
   pip install django djangorestframework drf-spectacular
   ```

2. **Run Migrations (Database configuration)**
   The project requires no hardcoded SQL. Django's ORM handles the SQLite mapping:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Populate Mock Hotel Data**
   A script has been provided to easily dump a clean list of base properties to interact with:
   ```bash
   python populate_database.py
   ```

4. **Launch the Service**
   ```bash
   python manage.py runserver 8000
   ```
   *The system relies on no strict API Keys to interact with initially to ensure easy Marker Evaluation and immediate Postman functionality.*

---

## Interactive API Documentation (Swagger)
For ease of grading and immediate interface testing, OpenAPI endpoints have been baked in via `drf-spectacular`.
Once the server is running, navigate your web browser to:
**[http://localhost:8000/openapi/ui/](http://localhost:8000/openapi/ui/)**

---

## Specific Endpoints Built

### 1. `getListOfHotels`
- **Method**: `GET`
- **Logic**: Returns the hardcoded dataset mapped to our DB models. The assignment specifies that the "hotel list needs to change based on check-in or check-out dates." If `checkin` and `checkout` query variables are supplied, the Django backend filters out properties that host an active, overlapping `Reservation`. 

**Example GET parameters:**
```bash
# Get all hotels freely
curl http://localhost:8000/getListOfHotels

# Get hotels excluding those booked in early June
curl "http://localhost:8000/getListOfHotels?checkin=2026-06-01&checkout=2026-06-10"
```

**JSON Output:**
```json
[
    { "name": "Oceanview Resort" },
    { "name": "Mountain Retreat" },
    { "name": "City Lights Inn" }
]
```

### 2. `reservationConfirmation`
- **Method**: `POST`
- **Logic**: Absorbs a deeply nested JSON payload. It registers the target hotel (creating it if newly discovered), creates the core booking schema verifying calendar logic, attaches all nested objects into the `Guest` database table mapping to the primary booking key, and responds purely with the Confirmation string.

**Example Request Payload (Postman / Raw JSON):**
```json
{
    "hotel_name": "Oceanview Resort",
    "checkin": "2026-06-01",
    "checkout": "2026-06-10",
    "guests_list": [
        { "guest_name": "John Doe", "gender": "Male" },
        { "guest_name": "Jane Doe", "gender": "Female" }
    ]
}
```

**Valid Response (HTTP 201 Created):**
```json
{
    "confirmation_number": "XH201LA85Q"
}
```

## Error Handling & Stability Constraints
The system prevents overlapping time glitches via backend serializer validation. If a user submits a payload where the check-out timestamp is prior to the check-in time, a `HTTP 400 Bad Request` acts rapidly to reject the insertion:

**Example Validation Rejection (HTTP 400):**
```json
{
    "checkout": [
        "The checkout date must be after the checkin date."
    ]
}
```

## Testing Protocol
A formal `APITestCase` suite containing 4 major testing blocks is present validating standard flow mapping, nested array parsing logic, constraint rejection logic, and date collision sorting.
To review tests natively, execute:
```bash
python manage.py test
```
