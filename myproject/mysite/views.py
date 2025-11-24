from rest_framework import viewsets, generics
from .filters import PropertyFilter
from .models import User, City, Property, Amenity, Booking, ImageProperty, Review
from .serializers import (UserListSerializer, UserDetailSerializer, PropertyListSerializer, PropertyDetailSerializers,
                          AmenitySerializers, CitySerializers,
                          BookingListSerializers, BookingDetailSerializers, ImagePropertySerializers, ReviewSerializers,
                          )

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

class UserListAPIView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserListSerializer

    def get_queryset(self):
        return User.objects.filter(id=self.request.user.id)



class UserDetailAPIView(generics.RetrieveAPIView):
    queryset = User.objects.all()
    serializer_class = UserDetailSerializer


    def get_queryset(self):
        return User.objects.filter(id=self.request.user.id)



class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializers



class PropertyListAPIView(generics.ListAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyListSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = PropertyFilter
    search_fields = ['title', 'description', 'address', 'city__city_name']
    ordering_fields = ['price_per_night', 'property_type']


class PropertyDetailAPIView(generics.RetrieveAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertyDetailSerializers


class AmenityViewSet(viewsets.ModelViewSet):
    queryset = Amenity.objects.all()
    serializer_class = AmenitySerializers

class BookingListAPIView(generics.ListAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingListSerializers


class BookingDetailAPIView(generics.RetrieveAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingDetailSerializers


class BookingCreateAPView(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingListSerializers

    def get_queryset(self):
        return Booking.objects.filter(gosts=self.request.user)



class ImagePropertyViewSet(viewsets.ModelViewSet):
    queryset = ImageProperty.objects.all()
    serializer_class = ImagePropertySerializers

class ReviewListAPIView(generics.ListAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializers
