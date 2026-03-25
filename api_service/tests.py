from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Hotel, Reservation, Guest

class BookingTests(APITestCase):

    def setUp(self):
        self.hostel = Hotel.objects.create(name="Oceanview Resort")

    def test_fetch_hotels_list(self):
        link = reverse('fetch_hotels_list')
        res = self.client.get(link)
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        self.assertEqual(len(res.data), 1)

    def test_book_reservation(self):
        link = reverse('confirm_reservation')
        payload = {
            "hotel_name": "Oceanview Resort",
            "checkin": "2026-06-01",
            "checkout": "2026-06-10",
            "guests_list": [
                { "guest_name": "Soundarya V.", "gender": "Female" }
            ]
        }
        res = self.client.post(link, payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        self.assertIn('confirmation_number', res.data)
        
        self.assertEqual(Reservation.objects.count(), 1)
        self.assertEqual(Guest.objects.count(), 1)

    def test_validation_logic(self):
        link = reverse('confirm_reservation')
        payload = {
            "hotel_name": "Oceanview Resort",
            "checkin": "2026-06-10",
            "checkout": "2026-06-01",
            "guests_list": [
                { "guest_name": "Soundarya V.", "gender": "Female" }
            ]
        }
        res = self.client.post(link, payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('checkout', res.data)

    def test_filter_unavailable_hotels(self):
        link_post = reverse('confirm_reservation')
        payload = {
            "hotel_name": "Oceanview Resort",
            "checkin": "2026-06-01",
            "checkout": "2026-06-10",
            "guests_list": [{"guest_name": "Test", "gender": "M"}]
        }
        self.client.post(link_post, payload, format='json')

        link_get = reverse('fetch_hotels_list')
        res = self.client.get(link_get, {'checkin': '2026-06-02', 'checkout': '2026-06-08'})
        self.assertEqual(res.status_code, status.HTTP_200_OK)
        # Should be excluded due to overlap
        self.assertEqual(len(res.data), 0)
