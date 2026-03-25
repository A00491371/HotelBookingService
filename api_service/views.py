from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes
from .models import Hotel, Reservation
from .serializers import HotelResponseSerializer, ReservationConfirmSerializer

@extend_schema(
    parameters=[
        OpenApiParameter(name='checkin', type=OpenApiTypes.DATE, location=OpenApiParameter.QUERY, description='Expected Check-in Date'),
        OpenApiParameter(name='checkout', type=OpenApiTypes.DATE, location=OpenApiParameter.QUERY, description='Expected Check-out Date')
    ],
    responses=HotelResponseSerializer(many=True),
    description="Retrieves available hotels, optionally filtering out properties occupied during the given date range."
)
@api_view(['GET'])
def getListOfHotels(request):
    c_in = request.query_params.get('checkin')
    c_out = request.query_params.get('checkout')

    all_hotels = Hotel.objects.all()

    if c_in and c_out:
        overlapping_books = Reservation.objects.filter(
            hotel__in=all_hotels,
            checkin__lt=c_out,
            checkout__gt=c_in
        )
        unavailable_hotel_ids = overlapping_books.values_list('hotel_id', flat=True)
        all_hotels = all_hotels.exclude(id__in=unavailable_hotel_ids)

    serialized = HotelResponseSerializer(all_hotels, many=True)
    return Response(serialized.data, status=status.HTTP_200_OK)

@extend_schema(
    request=ReservationConfirmSerializer,
    responses={
        201: OpenApiTypes.OBJECT,
        400: OpenApiTypes.OBJECT
    },
    description="Secures a reservation at a specific hotel with the accompanying guests, generating a confirmation ID."
)
@api_view(['POST'])
def reservationConfirmation(request):
    deserialized = ReservationConfirmSerializer(data=request.data)
    
    if deserialized.is_valid():
        saved_book = deserialized.save()
        return Response(
            {"confirmation_number": saved_book.confirmation_number}, 
            status=status.HTTP_201_CREATED
        )
    
    return Response(deserialized.errors, status=status.HTTP_400_BAD_REQUEST)
