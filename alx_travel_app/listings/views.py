from django.shortcuts import render
from rest_framework import viewsets
from .serializers import ListingsSerializer, BookingSerializer
from .models import Listings, Booking
from rest_framework.permissions import AllowAny

# Create your views here.
class ListingsViewSet(viewsets.ModelViewSet):
    queryset = Listings.objects.all()
    serializer_class = ListingsSerializer
    # permission_classes = [permission]

class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [AllowAny]

