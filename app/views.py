from django.shortcuts import render, redirect
from .models import Supplier, Product


def landingview(request):
    return render(request, 'landingpage.html')

# Product Views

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

def confirmdeleteproduct(request, id):
    product = Product.objects.get(id = id)
    context = {'product': product}
    return render (request,"confirmdelprod.html",context)


def deleteproduct(request, id):
    Product.objects.get(id = id).delete()
    return redirect(productlistview)

def edit_product_get(request, id):
        product = Product.objects.get(id = id)
        context = {'product': product}
        return render (request,"edit_product.html",context)


def edit_product_post(request, id):
        item = Product.objects.get(id = id)
        item.unitprice = request.POST['unitprice']
        item.unitsinstock = request.POST['unitsinstock']
        item.save()
        return redirect(productlistview)

def products_filtered(request, id):
        productlist = Product.objects.all()
        filteredproducts = productlist.filter(supplier = id)
        context = {'products': filteredproducts}
        return render (request,"productlist.html",context)

# Supplier Views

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

def searchsuppliers(request):
     search = request.POST['search']
     filtered = Supplier.objects.filter(companyname__icontains=search)
     context = {'suppliers': filtered}
     return render (request, 'supplierlist.html', context)

def confirmdeletesupplier(request, id):
    supplier = Supplier.objects.get(id = id)
    context = {'supplier': supplier}
    return render (request,"confirmdelsupp.html",context)

def deletesupplier(request, id):
    Supplier.objects.get(id = id).delete()
    return redirect(supplierlistview)

def edit_supplier_get(request, id):
        supplier = Supplier.objects.get(id = id)
        context = {'supplier': supplier}
        return render (request,"edit_supplier.html",context)
       
def edit_supplier_post(request, id):
        item = Supplier.objects.get(id = id)
        item.contactname = request.POST['contactname']
        item.save()
        return redirect(supplierlistview)
        