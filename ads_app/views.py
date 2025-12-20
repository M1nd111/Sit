from django.shortcuts import render
from django.db.models import Count, Avg
from .models import Category, Country

def index(request):
    category_stats = Category.objects.annotate(
        count=Count('product'),
        avg_price=Avg('product__price'),
        avg_popularity=Avg('product__popularity')
    ).order_by('-avg_popularity')

    country_stats = Country.objects.annotate(
        count=Count('product'),
        avg_price=Avg('product__price'),
        avg_popularity=Avg('product__popularity')
    ).order_by('-avg_popularity')

    return render(request, 'ads_app/index.html', {
        'age_stats': category_stats,      # оставляем старое имя для шаблона
        'salary_stats': country_stats,    # оставляем старое имя для шаблона
    })