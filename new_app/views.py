from django.shortcuts import render, redirect

from new_app.forms import ProductForm
from new_app.models import Product


# Create your views here.



def product(request):
    data = ProductForm()
    if request.method =='POST':
        data_2 = ProductForm(request.POST)
        if data_2.is_valid():
            data_2.save()
    return render(request, "add.html", {"data": data})




def views(request):
    data = Product.objects.all()
    return render(request, 'view.html', {'data':data})



def update(request,id):
    prod_up=Product.objects.get(id=id)
    if request.method == "POST":
        up_form = ProductForm(request.POST,instance=prod_up)
        if up_form.is_valid():
            up_form.save()
            return redirect('view')
    else:
        up_form = ProductForm(instance=prod_up)
    return render(request,'update.html',{'data':up_form})

def delete(request,id):
    prod_del=Product.objects.get(id=id)
    prod_del.delete()
    return redirect('view')

def index(request):
    return render(request, 'index.html')