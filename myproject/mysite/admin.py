from django.contrib import admin
from .models import (User, City, Property, Amenity, Booking, ImageProperty,
                     Review)
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin

@admin.register( Amenity, Booking)
class ProductAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }

class CityInline(admin.TabularInline, TranslationInlineModelAdmin):
    model = City
    extra = 1



@admin.register( Property)
class ProductAdmin(TranslationAdmin):
    inlines = [CityInline]

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }



admin.site.register(User)
admin.site.register(ImageProperty)
admin.site.register(Review)


