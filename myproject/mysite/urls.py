from rest_framework import routers
from django.urls import path, include

from .views import (UserListAPIView, UserDetailAPIView, PropertyListAPIView,
                    PropertyDetailAPIView, CityViewSet,
                    AmenityViewSet, BookingListAPIView, BookingDetailAPIView, ImagePropertyViewSet,
                    ReviewListAPIView)

router = routers.SimpleRouter()
router.register(f'amenity', AmenityViewSet)
router.register(f'ImageProperty', ImagePropertyViewSet)
router.register(f'city', CityViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('user/', UserListAPIView.as_view(), name='user_list'),
    path('user/<int:pk>/', UserDetailAPIView.as_view(), name='user_detail'),
    path('property/', PropertyListAPIView.as_view(), name='property_list'),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view(), name='property_detail'),
    path('Booking/', BookingListAPIView.as_view(), name='Booking_list'),
    path('Booking/<int:pk>/', BookingDetailAPIView.as_view(), name='Booking_detail'),
    path('reviews/', ReviewListAPIView.as_view(), name='review'),
]