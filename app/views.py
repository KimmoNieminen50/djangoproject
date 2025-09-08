from django.shortcuts import render, redirect
from .models import Supplier, Product

# Create your views here.

def landingview(request):
    return render(request, 'landingpage.html')

def productlistview(request):
    productlist = Product.objects.all()
    supplierlist = Supplier.objects.all()
    context = {'products': productlist, 'suppliers': supplierlist}  
    return render(request, 'productlist.html', context)

def addproduct(request):
    a = request.POST.get('productname')
    b = request.POST.get('packagesize')
    c = request.POST.get('unitprice')
    d = request.POST.get('unitsinstock')
    e = request.POST.get('supplier')
    Product(productname=a, packagesize=b, unitprice=c, unitsinstock=d, supplier=Supplier.objects.get(id=e)).save()
    return redirect(request.META['HTTP_REFERER'])

def supplierlistview(request):
    supplierlist = Supplier.objects.all()
    context = {'suppliers': supplierlist}    
    return render(request, 'supplierlist.html', context)

def addsupplier(request):
    a = request.POST.get('companyname')
    b = request.POST.get('contactname')
    c = request.POST.get('address')
    d = request.POST.get('phone')
    e = request.POST.get('email')
    f = request.POST.get('country')
    Supplier(companyname=a, contactname=b, address=c, phone=d, email=e, country=f).save()
    return redirect(request.META['HTTP_REFERER'])
