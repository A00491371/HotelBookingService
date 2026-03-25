from django.urls import path
from . import views

urlpatterns = [
    path('getListOfHotels', views.getListOfHotels, name='fetch_hotels_list'),
    path('reservationConfirmation', views.reservationConfirmation, name='confirm_reservation'),
]
