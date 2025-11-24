from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    user_name = models.CharField(max_length=20)
    RoleChoices = (
        ('guest', 'guest'),
        ('host', 'host')
    )
    role = models.CharField(max_length=20, choices=RoleChoices, default='guest')
    phone_number = PhoneNumberField()
    avatar = models.ImageField(upload_to='user_avatar', null=True, blank=True)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'



class Property(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price_per_night = models.PositiveIntegerField()
    address = models.TextField()
    PropertyTypeChoices = (
        ('apartment', 'apartment'),
        ('house', 'house'),
        ('studio', 'studio'),
    )
    property_type = models.CharField(max_length=40, choices=PropertyTypeChoices, default='house')
    RulesPropertyChoices = (
        ('no_smoking', 'no_smoking'),
        ('noPets', 'noPets'),
        ('allowed', ' allowed'),
    )
    role_property = models.CharField(max_length=15, choices=RulesPropertyChoices)
    max_quests = models.PositiveIntegerField()
    bed_rooms = models.PositiveIntegerField()
    bath_rooms = models.PositiveIntegerField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='properties')
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    def get_avg_rating(self):
        ratings = self.property_reviews.all()
        valid_ratings = [i.rating for i in ratings if i.rating is not None]

        if valid_ratings:
            return round(sum(valid_ratings) / len(valid_ratings), 1)
        return 0

    def get_price_for_two_nights(self, nights: int = 1):
        return self.price_per_night * nights

class City(models.Model):
    city_name = models.CharField(max_length=20)
    cities = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='citi')

    def __str__(self):
        return self.city_name

class Amenity(models.Model):
    amenity_name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to="amenities/")
    amenities = models.ManyToManyField(Property, related_name='amenity')

    def __str__(self):
        return self.amenity_name


class ImageProperty(models.Model):
    image = models.ImageField(upload_to='property_image', null=True, blank=True)
    property_image = models.ForeignKey(Property, on_delete=models.CASCADE, null=True, blank=True, related_name='property_images')


class Booking(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE)
    quest = models.ForeignKey(User, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    StatusPropertyChoices = (
        ('pending' ,'pending'),
        ('approved', 'approved'),
        ('rejected', 'rejected'),
        ('cancelled', 'cancelled'),
    )

class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='property_reviews')
    quest = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveIntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
