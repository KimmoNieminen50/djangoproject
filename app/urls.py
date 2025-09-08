from django.urls import path
from .views import landingview, productlistview, supplierlistview, addsupplier, addproduct

urlpatterns = [
    path('', landingview),

    # Product urls
    path('products/', productlistview),
    path('add-product/', addproduct),

    # Supplier urls
    path('suppliers/', supplierlistview),
    path('add-supplier/', addsupplier),
]
