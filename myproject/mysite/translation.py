from .models import  City, Property, Amenity, Booking, ImageProperty, Review
from modeltranslation.translator import TranslationOptions,register



@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)


@register(ImageProperty)
class ImagePropertyTranslationOptions(TranslationOptions):
    fields = ('property_image',)



@register(Property)
class PropertyTranslationOptions(TranslationOptions):
    fields = ('description', 'title')


@register(Amenity)
class AmenityTranslationOptions(TranslationOptions):
    fields = ('amenity_name',)


@register(Booking)
class BookingTranslationOptions(TranslationOptions):
    fields = ('property',)


@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('rating', 'comment', 'created_at', 'quest')


