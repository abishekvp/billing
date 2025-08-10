from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from app import models as md
from django.http import JsonResponse
from django.db import models
from django.utils import timezone

@login_required(login_url='signin')
def dashboard(request):
    data = {}
    today = timezone.localdate()
    orders = md.Orders.objects.filter(created_at__date=today)
    data['orders_count'] = md.Orders.objects.filter(created_at__date=today).count()
    data['orders'] = []
    data['total_order_price'] = 0
    for order in orders:
        data['orders'].append({
            "id": order.id,
            "product": order.product.name,
            "quantity": order.quantity,
            "price": order.price,
            "time": order.created_at,
            "contact": order.contact,
        })
        data['total_order_price'] += order.price
    return render(request, 'dashboard.html', data)

def orders(request):
    data = {}
    orders = md.Orders.objects.all()
    data['orders'] = []
    data['total_order_price'] = 0
    for order in orders:
        data['orders'].append({
            "id": order.id,
            "product": order.product.name,
            "quantity": order.quantity,
            "price": order.price,
            "time": order.created_at,
            "contact": order.contact,
        })
        data['total_order_price'] += order.price
    return render(request, 'orders.html', data)

def add_order(request):
    product_id = request.POST.get('product-id')
    product = md.Products.objects.get(id=product_id)
    quantity = int(request.POST.get('order-quantity'))
    contact = request.POST.get('order-contact')
    md.Orders.objects.create(product=product, quantity=quantity, price=quantity*product.price, contact=contact)
    return JsonResponse({
        "status": 200,
        "message": "Order Created"
    })

def products(request):
    data = {}
    products = md.Products.objects.all()
    categories = md.Category.objects.all()
    data['products'] = []
    data['total_products'] = md.Products.objects.count()
    for product in products:
        data['products'].append({
            "id": product.id,
            "name": product.name,
            "category": product.category.name,
            "price": product.price,
            "quantity": product.quantity
        })
    data['categories'] = []
    for category in categories:
        data['categories'].append({
            "id": category.id,
            "name": category.name
        })
    return render(request, 'products.html', data)

def get_products(request):
    data = {}
    products = md.Products.objects.all()
    data['products'] = []
    for product in products:
        data['products'].append({
            "id": product.id,
            "name": product.name,
            "category": product.category.name,
            "price": product.price,
            "quantity": product.quantity
        })
    data['status'] = 200
    return JsonResponse(data)

def get_product(request):
    return_dict = {}
    product_id = request.GET.get('id')
    product = md.Products.objects.get(id=product_id)
    categories = md.Category.objects.all()
    return_dict['categories'] = []
    for category in categories:
        return_dict['categories'].append({
            'name': category.name,
            'id': category.id
        })
    return_dict['name'] = product.name
    return_dict['category'] = product.category.name
    return_dict['category_id'] = product.category.id
    return_dict['price'] = product.price
    return_dict['quantity'] = product.quantity
    return_dict['status'] = 200
    return JsonResponse(return_dict)

def search_product(request):
    query = request.GET.get("q", "").strip()
    results = []
    if query:
        products = md.Products.objects.filter(
            models.Q(name__icontains=query) | models.Q(price__icontains=query)
        )[:10]
        results = [{"id": product.id, "name": product.name, "price": product.price} for product in products]
    return JsonResponse(results, safe=False)

def create_product(request):
    product_name = str(request.POST.get('product-name')).strip()
    product_category = str(request.POST.get('product-category')).strip()
    product_price = str(request.POST.get('product-price')).strip()
    product_quantity = str(request.POST.get('product-quantity', 1)).strip()
    category = md.Category.objects.get(id=product_category)
    product_params = {
        "category": category,
        "name": product_name,
        "price": product_price,
        "quantity": product_quantity,
    }
    md.Products.objects.create(**product_params)
    return JsonResponse({"status": 200, "message": "Product created successfully"})

def edit_product(request):
    product = md.Products.objects.get(id=int(request.POST.get('edit-product-id')))
    if product:
        product.name = str(request.POST.get('edit-product-name')).strip()
        product.price = str(request.POST.get('edit-product-price')).strip()
        product.quantity = str(request.POST.get('edit-product-quantity', 1)).strip()
        product.category = md.Category.objects.get(id=request.POST.get('edit-product-category'))
        product.save()
        return JsonResponse({'status': 200, 'message': 'Product updated successfully'})
    return JsonResponse({'status': 500, 'message': 'Product not found'})

def delete_product(request):
    import json
    from django.db.models import ProtectedError
    from django.db import IntegrityError
    data = json.loads(request.body)
    product_id = data.get("id")
    return_dict = {'status': 200, 'message': 'Product Deleted'}
    try:
        product = md.Products.objects.get(id=product_id)
        product.delete()
    except md.Products.DoesNotExist:
        return_dict['status'] = 500
        return_dict['message'] = 'Product not found'
    except ProtectedError:
        return_dict['status'] = 500
        return_dict['message'] = 'Cannot delete product because it is protected or referenced by other objects.'
    except IntegrityError:
        return_dict['status'] = 500
        return_dict['message'] = 'Cannot delete product due to integrity/cascade constraints.'
    except Exception as e:
        return_dict['status'] = 500
        return_dict['message'] = str(e)
    return JsonResponse(return_dict)

def categories(request):
    data = {}
    categories = md.Category.objects.all()
    data['categories'] = []
    for category in categories:
        data['categories'].append({
            "id": category.id,
            "name": category.name
        })
    data['total_categories'] = md.Category.objects.count()
    return render(request, 'categories.html', data)

def get_category(request):
    return_dict = {}
    category_id = request.GET.get('id')
    category = md.Category.objects.get(id=category_id)
    return_dict['name'] = category.name
    return_dict['status'] = 200
    return JsonResponse(return_dict)

def edit_category(request):
    return_dict = {}
    category_id = request.POST.get('edit-category-id')
    category = md.Category.objects.get(id=category_id)
    category.name = request.POST.get('edit-category-name')
    category.save()
    return_dict['status'] = 200
    return_dict['message'] = "Category updated"
    return JsonResponse(return_dict)

def get_categories(request):
    data = {}
    categories = md.Category.objects.all()
    data['categories'] = []
    for category in categories:
        data['categories'].append({
            "id": category.id,
            "name": category.name
        })
    return JsonResponse(data)

def create_category(request):
    return_dict = {}
    name = request.POST.get("category-name")
    md.Category.objects.create(name=name)
    return_dict['status'] = 200
    return_dict['message'] = "Category created successfully"
    return JsonResponse(return_dict, safe=False)

def delete_category(request):
    import json
    data = json.loads(request.body)
    category_id = data.get("id")
    category = md.Category.objects.get(id=category_id)
    category.delete()
    return JsonResponse({'status': 200, 'message': 'Category Deleted'})

# Components
def index(request):
    return render(request, 'index.html')

def cp_datetime(request):
    return render(request, 'cp_datetime.html')

def cp_bstoggle(request):
    return render(request, 'cp_bstoggle.html')

def ui_typography(request):
    return render(request, 'ui_typography.html')

def ui_colors(request):
    return render(request, 'ui_colors.html')

def ui_fontawesome(request):
    return render(request, 'ui_fontawesome.html')

def ui_themify(request):
    return render(request, 'ui_themify.html')

def ui_buttons(request):
    return render(request, 'ui_buttons.html')

def ui_cards(request):
    return render(request, 'ui_cards.html')

def ui_modals(request):
    return render(request, 'ui_modals.html')

def ui_toastr(request):
    return render(request, 'ui_toastr.html')

def tb_basic(request):
    return render(request, 'tb_basic.html')

def tb_datatables(request):
    return render(request, 'tb_datatables.html')

def fm_control(request):
    return render(request, 'fm_control.html')

def fm_ckeditor_classic(request):
    return render(request, 'fm_ckeditor_classic.html')

def fm_ckeditor_balloon(request):
    return render(request, 'fm_ckeditor_balloon.html')

def fm_ckeditor_block(request):
    return render(request, 'fm_ckeditor_block.html')

def fm_ckeditor_inline(request):
    return render(request, 'fm_ckeditor_inline.html')

def fm_ckeditor_document(request):
    return render(request, 'fm_ckeditor_document.html')

def ch_apexcharts(request):
    return render(request, 'ch_apexcharts.html')

def pg_login(request):
    return render(request, 'pg_login.html')

def documentation(request):
    return render(request, 'documentation.html')
