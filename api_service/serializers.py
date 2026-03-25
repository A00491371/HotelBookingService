from rest_framework import serializers
from .models import Hotel, Reservation, Guest

class HotelResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = ['name']

class GuestInputSerializer(serializers.ModelSerializer):
    class Meta:
        model = Guest
        fields = ['guest_name', 'gender']

class ReservationConfirmSerializer(serializers.ModelSerializer):
    guests_list = GuestInputSerializer(many=True)
    hotel_name = serializers.CharField(write_only=True)
    
    class Meta:
        model = Reservation
        fields = ['hotel_name', 'checkin', 'checkout', 'guests_list', 'confirmation_number']
        read_only_fields = ['confirmation_number']

    def validate(self, attrs):
        checkin_dt = attrs.get('checkin')
        checkout_dt = attrs.get('checkout')

        if checkin_dt and checkout_dt and checkout_dt <= checkin_dt:
            raise serializers.ValidationError({"checkout": "The checkout date must be after the checkin date."})

        return attrs

    def create(self, validated_data):
        guests_info = validated_data.pop('guests_list', [])
        hotel_n = validated_data.pop('hotel_name')
        
        target_hotel, _ = Hotel.objects.get_or_create(name=hotel_n)
        
        new_reservation = Reservation.objects.create(hotel=target_hotel, **validated_data)
        
        for g_data in guests_info:
            Guest.objects.create(reservation=new_reservation, **g_data)
            
        return new_reservation
