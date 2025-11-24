from .models import Property
from django_filters import filterset

class PropertyFilter(filterset.FilterSet):
    class Meta:
        model = Property
        fields = {
            'price_per_night': ['gt', 'lt'],
            'max_quests': ['gt', 'lt'],
        }