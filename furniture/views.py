from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.core.serializers import serialize
import json
from .models import Furniture, Category
from .forms import FurnitureForm, CategoryForm

# ----- CRUD для мебели -----
def furniture_list(request):
    """Страница списка мебели (рендеринг)"""
    categories = Category.objects.all()
    return render(request, 'furniture/list.html', {'categories': categories})

def furniture_detail(request, pk):
    furniture = get_object_or_404(Furniture, pk=pk)
    return render(request, 'furniture/detail.html', {'item': furniture})

def furniture_create(request):
    if request.method == 'POST':
        form = FurnitureForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Предмет мебели добавлен")
            return redirect('furniture:list')
    else:
        form = FurnitureForm()
    return render(request, 'furniture/form.html', {'form': form, 'title': 'Добавить мебель'})

def furniture_update(request, pk):
    item = get_object_or_404(Furniture, pk=pk)
    if request.method == 'POST':
        form = FurnitureForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, "Изменения сохранены")
            return redirect('furniture:detail', pk=item.pk)
    else:
        form = FurnitureForm(instance=item)
    return render(request, 'furniture/form.html', {'form': form, 'title': 'Редактировать'})

def furniture_delete(request, pk):
    item = get_object_or_404(Furniture, pk=pk)
    if request.method == 'POST':
        item.delete()
        messages.success(request, "Предмет удалён")
        return redirect('furniture:list')
    return render(request, 'furniture/confirm_delete.html', {'item': item})

# ----- CRUD для категорий (упрощённо) -----
def category_list(request):
    categories = Category.objects.all()
    return render(request, 'furniture/category_list.html', {'categories': categories})

def category_create(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Категория создана")
            return redirect('furniture:category_list')
    else:
        form = CategoryForm()
    return render(request, 'furniture/category_form.html', {'form': form})

def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            messages.success(request, "Категория обновлена")
            return redirect('furniture:category_list')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'furniture/category_form.html', {'form': form, 'title': 'Редактировать категорию'})

def category_delete(request, pk):
    cat = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        cat.delete()
        messages.success(request, "Категория удалена")
        return redirect('furniture:category_list')
    return render(request, 'furniture/category_confirm_delete.html', {'category': cat})

# ----- API для динамической фильтрации -----
def furniture_api(request):
    furniture = Furniture.objects.select_related('category')
    type_filter = request.GET.get('type')
    category_id = request.GET.get('category')
    search = request.GET.get('search', '')

    if type_filter and type_filter != '':
        furniture = furniture.filter(category__type=type_filter)
    if category_id and category_id != '':
        furniture = furniture.filter(category_id=category_id)
    if search:
        furniture = furniture.filter(name__icontains=search)

    data = []
    for item in furniture:
        data.append({
            'id': item.id,
            'name': item.name,
            'category_name': item.category.name,
            'price': str(item.price),
            'thumbnail': item.thumbnail.url if item.thumbnail else '',
            'description': item.description[:100],
        })
    return JsonResponse(data, safe=False)
