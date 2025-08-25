from django.urls import path
from .views import landingview, productlistview, supplierlistview

urlpatterns = [
    path('', landingview),

    # Product urls
    path('products/', productlistview),

    # Supplier urls
    path('suppliers/', supplierlistview),
]
