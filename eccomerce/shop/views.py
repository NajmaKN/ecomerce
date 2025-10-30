from django.shortcuts import render
from django.views import View
from shop.models import Category


class Categoryview(View):
    def get(self, request):
        b=Category.objects.all()
        context={'categories':b}
        return render(request, 'category.html',context)
class ProductView(View):
    def get(self, request):
        c=Category.objects.get(id=i)
        context={'categories':c}
        return render(request, 'products.html',context)
# Create your views here.
