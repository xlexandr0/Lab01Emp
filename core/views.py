from django.shortcuts import render
from .models import Item, Category

def item_list(request):
    items = Item.objects.all()
    categories = Category.objects.all()
    return render(request, 'core/item_list.html', {
        'items': items,
        'categories': categories,
    })
