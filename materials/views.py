from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Sum, F, Count
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Material, MaterialTransaction
from .forms import MaterialForm, MaterialTransactionForm, MaterialSearchForm


def dashboard(request):
    """Dashboard view showing overview of materials and transactions"""
    total_materials = Material.objects.count()
    total_value = (
        Material.objects.aggregate(total=Sum(F('current_stock') * F('price_per_unit')))[
            'total'
        ]
        or 0
    )

    low_stock_materials = Material.objects.filter(
        current_stock__lte=F('min_stock_level')
    ).count()

    out_of_stock = Material.objects.filter(current_stock=0).count()

    recent_transactions = MaterialTransaction.objects.select_related('material')[:10]

    # Category summary
    category_summary = (
        Material.objects.values('category')
        .annotate(
            count=Count('id'), total_value=Sum(F('current_stock') * F('price_per_unit'))
        )
        .order_by('-total_value')
    )

    context = {
        'total_materials': total_materials,
        'total_value': total_value,
        'low_stock_materials': low_stock_materials,
        'out_of_stock': out_of_stock,
        'recent_transactions': recent_transactions,
        'category_summary': category_summary,
    }

    return render(request, 'materials/dashboard.html', context)


def material_list(request):
    """List all materials with search and filtering"""
    materials = Material.objects.all()
    search_form = MaterialSearchForm(request.GET)

    if search_form.is_valid():
        name = search_form.cleaned_data.get('name')
        category = search_form.cleaned_data.get('category')
        unit_of_measure = search_form.cleaned_data.get('unit_of_measure')
        stock_status = search_form.cleaned_data.get('stock_status')
        min_price = search_form.cleaned_data.get('min_price')
        max_price = search_form.cleaned_data.get('max_price')

        if name:
            materials = materials.filter(name__icontains=name)
        if category:
            materials = materials.filter(category=category)
        if unit_of_measure:
            materials = materials.filter(unit_of_measure=unit_of_measure)
        if stock_status:
            if stock_status == 'low':
                materials = materials.filter(current_stock__lte=F('min_stock_level'))
            elif stock_status == 'out':
                materials = materials.filter(current_stock=0)
            elif stock_status == 'ok':
                materials = materials.filter(current_stock__gt=F('min_stock_level'))
        if min_price is not None:
            materials = materials.filter(price_per_unit__gte=min_price)
        if max_price is not None:
            materials = materials.filter(price_per_unit__lte=max_price)

    # Pagination
    paginator = Paginator(materials, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'search_form': search_form,
        'total_materials': materials.count(),
    }

    return render(request, 'materials/material_list.html', context)


@login_required
def material_create(request):
    """Create a new material"""
    if request.method == 'POST':
        form = MaterialForm(request.POST)
        if form.is_valid():
            material = form.save()
            messages.success(
                request, f'Material "{material.name}" created successfully!'
            )
            return redirect('materials:material_detail', pk=material.pk)
    else:
        form = MaterialForm()

    context = {
        'form': form,
        'title': 'Add New Material',
        'button_text': 'Create Material',
    }

    return render(request, 'materials/material_form.html', context)


@login_required
def material_edit(request, pk):
    """Edit an existing material"""
    material = get_object_or_404(Material, pk=pk)

    if request.method == 'POST':
        form = MaterialForm(request.POST, instance=material)
        if form.is_valid():
            form.save()
            messages.success(
                request, f'Material "{material.name}" updated successfully!'
            )
            return redirect('materials:material_detail', pk=material.pk)
    else:
        form = MaterialForm(instance=material)

    context = {
        'form': form,
        'material': material,
        'title': f'Edit Material: {material.name}',
        'button_text': 'Update Material',
    }

    return render(request, 'materials/material_form.html', context)


def material_detail(request, pk):
    """Show material details and transaction history"""
    material = get_object_or_404(Material, pk=pk)
    transactions = material.transactions.all()[:20]  

    context = {
        'material': material,
        'transactions': transactions,
    }

    return render(request, 'materials/material_detail.html', context)


@login_required
@require_POST
def material_delete(request, pk):
    """Delete a material"""
    material = get_object_or_404(Material, pk=pk)
    material_name = material.name

    if material.transactions.exists():
        messages.error(
            request, f'Cannot delete "{material_name}" - it has transaction history.'
        )
    else:
        material.delete()
        messages.success(request, f'Material "{material_name}" deleted successfully!')

    return redirect('materials:material_list')


def transaction_list(request):
    """List all transactions with filtering"""
    transactions = MaterialTransaction.objects.select_related('material').all()

    # Filter by transaction type
    transaction_type = request.GET.get('type')
    if transaction_type:
        transactions = transactions.filter(transaction_type=transaction_type)

    # Filter by material
    material_id = request.GET.get('material')
    if material_id:
        transactions = transactions.filter(material_id=material_id)

    # Pagination
    paginator = Paginator(transactions, 25)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Get all materials for filter dropdown
    materials = Material.objects.all()

    context = {
        'page_obj': page_obj,
        'materials': materials,
        'transaction_type': transaction_type,
        'material_id': material_id,
    }

    return render(request, 'materials/transaction_list.html', context)


@login_required
def transaction_create(request):
    """Create a new transaction"""
    if request.method == 'POST':
        form = MaterialTransactionForm(request.POST)
        if form.is_valid():
            transaction = form.save()
            messages.success(
                request,
                f'{transaction.get_transaction_type_display()} transaction for "{transaction.material.name}" created successfully!',
            )
            return redirect('materials:transaction_list')
    else:
        # Pre-select transaction type from URL parameter
        initial = {}
        transaction_type = request.GET.get('type')
        if transaction_type:
            initial['transaction_type'] = transaction_type
        form = MaterialTransactionForm(initial=initial)

    context = {
        'form': form,
        'title': 'Create Transaction',
        'button_text': 'Create Transaction',
    }

    return render(request, 'materials/transaction_form.html', context)


def transaction_detail(request, pk):
    """Show transaction details"""
    transaction = get_object_or_404(MaterialTransaction, pk=pk)

    context = {
        'transaction': transaction,
    }

    return render(request, 'materials/transaction_detail.html', context)


# API views for AJAX requests
def material_stock_api(request, pk):
    """API endpoint to get material stock information"""
    try:
        material = Material.objects.get(pk=pk)
        data = {
            'id': material.id,
            'name': material.name,
            'current_stock': float(material.current_stock),
            'unit_of_measure': material.unit_of_measure,
            'price_per_unit': float(material.price_per_unit),
            'stock_status': material.stock_status,
        }
        return JsonResponse({'success': True, 'data': data})
    except Material.DoesNotExist:
        return JsonResponse(
            {'success': False, 'error': 'Material not found'}, status=404
        )
