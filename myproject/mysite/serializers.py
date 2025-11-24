from rest_framework import serializers
from .models import User, City, Property, Amenity, Booking, ImageProperty, Review
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('first_name','last_name', 'username', 'email', 'password',
                  'phone_number',)
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class UserListSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['id', 'first_name']


class UserDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['user_name', 'role', 'phone_number', 'avatar']



class UserNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['first_name', 'last_name']




class CitySerializers(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name',]


class ImagePropertySerializers(serializers.ModelSerializer):
    class Meta:
        model = ImageProperty
        fields = ['property_image']


class PropertyListSerializer(serializers.ModelSerializer):
    images = ImagePropertySerializers(many=True, read_only=True)
    get_avg_rating = serializers.SerializerMethodField()
    get_price_for_two_nights = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = [ 'id', 'title', 'price_per_night',
            'images', 'get_avg_rating', 'get_price_for_two_nights']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_price_for_two_nights(self, obj):
        return obj.get_price_for_two_nights()


class ReviewSerializers(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['property', 'quest', 'rating', 'comment']




class AmenitySerializers(serializers.ModelSerializer):

    class Meta:
        model = Amenity
        fields = ['amenity_name', 'icon', 'amenities']



class PropertyDetailSerializers(serializers.ModelSerializer):
    city = CitySerializers(many=True, read_only=True)
    amenities = AmenitySerializers(many=True, read_only=True)
    images = ImagePropertySerializers(many=True, read_only=True)
    owner = UserNameSerializer()
    reviews = ReviewSerializers(many=True, read_only=True)
    comment = ReviewSerializers(many=True, read_only=True)

    class Meta:
        model = Property
        fields = ['id', 'title', 'description', 'price_per_night','address', 'property_type', 'role_property',
                  'max_quests', 'reviews', 'images','amenities', 'city','owner','description','is_active',
                  'bed_rooms', 'bath_rooms','owner', 'is_active', 'get_avg_rating', 'comment']

class BookingSerializers(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = '__all__'

class BookingListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'check_in', 'check_out']

class BookingDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['property', 'quest']



