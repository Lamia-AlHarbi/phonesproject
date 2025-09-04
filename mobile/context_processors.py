from django.db.models import Sum
from .models import Cart

def Cart_total(request):
    total=Cart.objects.aggregate(total=Sum("quntity"))["total"] or 0
    return {"Cart_total":total}