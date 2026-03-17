from django.shortcuts import render,redirect
from django.http import HttpResponse
from  .models import Item
from .forms import ItemForm
from django.contrib.auth.decorators import login_required
#generic class  based views for CRUD
from django.views.generic.list import ListView
from  django.views.generic.detail import DetailView
# Create your views here.

def index(req):
    return HttpResponse("<h1>WEL COME</h1>")

# @login_required
# def item(req):
#     item_list=Item.objects.all()
#     content={
#             'item_list':item_list
#     }
#     return render(req,'myapp/index.html',content)


class Itemview(ListView):
    model =Item
    template_name = 'myapp/index.html'
    context_object_name = 'item_list'

def details(req,id):
    item =Item.objects.get(id=id)
    content={
            'item':item
    }
    return render (req,'myapp/details.html',content)

# class Detailsview(DetailView):
#     model =Item
#     template_name = 'myapp/details.html'


def create_item(req):
    form=ItemForm(req.POST or None)
    if req.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('myapp:item')


    content={
            'form':form
    }
    return render(req,'myapp/item.html',content)

@login_required
def update_item(req,id):
    item=Item.objects.get(id=id)
    form= ItemForm(req.POST or None, instance=item)#send the instance ot he item so thata we can see in the web page
    if req.method =="POST":
        if form.is_valid():
            form.save()
            return redirect('myapp:item')
        
    content={
        'form':form
    }
    return render(req,'myapp/item.html',content)

@login_required
def delete_item(req,id):
    item=Item.objects.get(id=id)
    if req.method=='POST':
        item.delete()
        return redirect('myapp:item')

       
    return render(req,'myapp/delete.html')


