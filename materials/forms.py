from django import forms
from django.core.validators import MinValueValidator
from decimal import Decimal
from .models import Material, MaterialTransaction


class MaterialForm(forms.ModelForm):
    """Form for creating and editing materials"""

    class Meta:
        model = Material
        fields = [
            'name',
            'category',
            'unit_of_measure',
            'price_per_unit',
            'current_stock',
            'min_stock_level',
            'description',
        ]
        widgets = {
            'name': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'Enter material name'}
            ),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'unit_of_measure': forms.Select(attrs={'class': 'form-control'}),
            'price_per_unit': forms.NumberInput(
                attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}
            ),
            'current_stock': forms.NumberInput(
                attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}
            ),
            'min_stock_level': forms.NumberInput(
                attrs={'class': 'form-control', 'step': '0.01', 'min': '0'}
            ),
            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Enter description (optional)',
                }
            ),
        }

    def clean_price_per_unit(self):
        price = self.cleaned_data.get('price_per_unit')
        if price and price <= 0:
            raise forms.ValidationError("Price must be greater than zero.")
        return price

    def clean_current_stock(self):
        stock = self.cleaned_data.get('current_stock')
        if stock and stock < 0:
            raise forms.ValidationError("Stock cannot be negative.")
        return stock


class MaterialTransactionForm(forms.ModelForm):
    """Form for creating material transactions"""

    class Meta:
        model = MaterialTransaction
        fields = [
            'material',
            'transaction_type',
            'quantity',
            'unit_price',
            'reference_number',
            'supplier',
            'project',
            'notes',
        ]
        widgets = {
            'material': forms.Select(attrs={'class': 'form-control'}),
            'transaction_type': forms.Select(attrs={'class': 'form-control'}),
            'quantity': forms.NumberInput(
                attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}
            ),
            'unit_price': forms.NumberInput(
                attrs={'class': 'form-control', 'step': '0.01', 'min': '0.01'}
            ),
            'reference_number': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Invoice/PO number (optional)',
                }
            ),
            'supplier': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Supplier name (optional)',
                }
            ),
            'project': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Project name (optional)',
                }
            ),
            'notes': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Additional notes (optional)',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter materials to only show those with stock > 0 for stock out transactions
        if (
            'transaction_type' in self.initial
            and self.initial['transaction_type'] == 'out'
        ):
            self.fields['material'].queryset = Material.objects.filter(
                current_stock__gt=0
            )

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')
        if quantity and quantity <= 0:
            raise forms.ValidationError("Quantity must be greater than zero.")
        return quantity

    def clean_unit_price(self):
        price = self.cleaned_data.get('unit_price')
        if price and price <= 0:
            raise forms.ValidationError("Unit price must be greater than zero.")
        return price

    def clean(self):
        cleaned_data = super().clean()
        transaction_type = cleaned_data.get('transaction_type')
        material = cleaned_data.get('material')
        quantity = cleaned_data.get('quantity')

        if transaction_type == 'out' and material and quantity:
            if material.current_stock < quantity:
                raise forms.ValidationError(
                    f"Insufficient stock. Available: {material.current_stock} {material.unit_of_measure}"
                )

        return cleaned_data


class MaterialSearchForm(forms.Form):
    """Form for searching and filtering materials"""

    name = forms.CharField(
        required=False,
        widget=forms.TextInput(
            attrs={'class': 'form-control', 'placeholder': 'Search by name'}
        ),
    )
    category = forms.ChoiceField(
        choices=[('', 'All Categories')] + Material.CATEGORY_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    unit_of_measure = forms.ChoiceField(
        choices=[('', 'All Units')] + Material.UNIT_CHOICES,
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    stock_status = forms.ChoiceField(
        choices=[
            ('', 'All Status'),
            ('ok', 'In Stock'),
            ('low', 'Low Stock'),
            ('out', 'Out of Stock'),
        ],
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'}),
    )
    min_price = forms.DecimalField(
        required=False,
        min_value=0,
        decimal_places=2,
        widget=forms.NumberInput(
            attrs={'class': 'form-control', 'placeholder': 'Min price', 'step': '0.01'}
        ),
    )
    max_price = forms.DecimalField(
        required=False,
        min_value=0,
        decimal_places=2,
        widget=forms.NumberInput(
            attrs={'class': 'form-control', 'placeholder': 'Max price', 'step': '0.01'}
        ),
    )
