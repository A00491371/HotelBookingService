import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hotel_booking.settings')
django.setup()

from api_service.models import Hotel

def generate_hotels():
    hotel_names = [
        "Oceanview Resort",
        "Mountain Retreat",
        "City Lights Inn",
        "The Peninsula",
        "Beverly Hills Hotel"
    ]
    
    count = 0
    for h in hotel_names:
        obj, created = Hotel.objects.get_or_create(name=h)
        if created:
            count += 1
            
    print(f"Successfully generated {count} mock hotels.")

if __name__ == '__main__':
    generate_hotels()
