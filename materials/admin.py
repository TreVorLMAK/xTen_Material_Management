from django.contrib import admin
from django.utils.html import format_html
from .models import Material, MaterialTransaction


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = [
        'name',
        'category',
        'unit_of_measure',
        'price_per_unit',
        'current_stock',
        'min_stock_level',
        'total_value',
        'stock_status_display',
        'created_at',
    ]
    list_filter = ['category', 'unit_of_measure', 'created_at']
    search_fields = ['name', 'description']
    list_editable = ['price_per_unit', 'min_stock_level']
    readonly_fields = ['current_stock', 'total_value', 'created_at', 'updated_at']

    fieldsets = (
        ('Basic Information', {'fields': ('name', 'category', 'description')}),
        ('Pricing & Units', {'fields': ('price_per_unit', 'unit_of_measure')}),
        ('Stock Management', {'fields': ('current_stock', 'min_stock_level')}),
        (
            'Timestamps',
            {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)},
        ),
    )

    def stock_status_display(self, obj):
        """Display stock status with color coding"""
        status_colors = {'ok': 'green', 'low': 'orange', 'out': 'red'}
        color = status_colors.get(obj.stock_status, 'black')
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color,
            (
                obj.get_stock_status_display()
                if hasattr(obj, 'get_stock_status_display')
                else obj.stock_status.upper()
            ),
        )

    stock_status_display.short_description = 'Stock Status'

    def total_value(self, obj):
        """Display total value with currency formatting"""
        return f"${obj.total_value:,.2f}"

    total_value.short_description = 'Total Value'


@admin.register(MaterialTransaction)
class MaterialTransactionAdmin(admin.ModelAdmin):
    list_display = [
        'material',
        'transaction_type',
        'quantity',
        'unit_price',
        'total_amount',
        'supplier',
        'transaction_date',
    ]
    list_filter = ['transaction_type', 'transaction_date', 'material__category']
    search_fields = ['material__name', 'supplier', 'reference_number', 'notes']
    readonly_fields = ['total_amount', 'transaction_date']

    fieldsets = (
        (
            'Transaction Details',
            {
                'fields': (
                    'material',
                    'transaction_type',
                    'quantity',
                    'unit_price',
                    'total_amount',
                )
            },
        ),
        (
            'Reference Information',
            {'fields': ('reference_number', 'supplier', 'project')},
        ),
        ('Additional Information', {'fields': ('notes', 'transaction_date')}),
    )

    def save_model(self, request, obj, form, change):
        """Custom save to handle stock updates properly"""
        if change:
            # If editing, we need to reverse the previous transaction
            old_obj = MaterialTransaction.objects.get(pk=obj.pk)
            if old_obj.transaction_type == 'in':
                old_obj.material.current_stock -= old_obj.quantity
            elif old_obj.transaction_type == 'out':
                old_obj.material.current_stock += old_obj.quantity
            old_obj.material.save()

        # Save the new transaction
        super().save_model(request, obj, form, change)
