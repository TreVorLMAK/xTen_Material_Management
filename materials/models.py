from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal


class Material(models.Model):
    """Model for construction materials"""

    CATEGORY_CHOICES = [
        ('cement', 'Cement'),
        ('rod', 'Steel Rod'),
        ('block', 'Concrete Block'),
        ('sand', 'Sand'),
        ('aggregate', 'Aggregate'),
        ('brick', 'Brick'),
        ('wood', 'Wood'),
        ('paint', 'Paint'),
        ('electrical', 'Electrical'),
        ('plumbing', 'Plumbing'),
        ('other', 'Other'),
    ]

    UNIT_CHOICES = [
        ('kg', 'Kilogram'),
        ('piece', 'Piece'),
        ('bag', 'Bag'),
        ('ton', 'Ton'),
        ('m3', 'Cubic Meter'),
        ('m2', 'Square Meter'),
        ('m', 'Meter'),
        ('liter', 'Liter'),
        ('box', 'Box'),
        ('roll', 'Roll'),
    ]

    name = models.CharField(max_length=200, help_text="Name of the material")
    category = models.CharField(
        max_length=50, choices=CATEGORY_CHOICES, default='other'
    )
    unit_of_measure = models.CharField(
        max_length=20, choices=UNIT_CHOICES, default='kg'
    )
    price_per_unit = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        help_text="Price per unit in currency",
    )
    current_stock = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(Decimal('0.00'))],
        help_text="Current stock quantity",
    )
    min_stock_level = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(Decimal('0.00'))],
        help_text="Minimum stock level for alerts",
    )
    description = models.TextField(blank=True, help_text="Additional description")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Material'
        verbose_name_plural = 'Materials'

    def __str__(self):
        return f"{self.name} ({self.category})"

    @property
    def total_value(self):
        """Calculate total value of current stock"""
        return self.current_stock * self.price_per_unit

    @property
    def stock_status(self):
        """Get stock status for alerts"""
        if self.current_stock <= self.min_stock_level:
            return 'low'
        elif self.current_stock == 0:
            return 'out'
        else:
            return 'ok'


class MaterialTransaction(models.Model):
    """Model for tracking material stock in/out transactions"""

    TRANSACTION_TYPES = [
        ('in', 'Stock In'),
        ('out', 'Stock Out'),
        ('adjustment', 'Stock Adjustment'),
    ]

    material = models.ForeignKey(
        Material, on_delete=models.CASCADE, related_name='transactions'
    )
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPES)
    quantity = models.DecimalField(
        max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))]
    )
    unit_price = models.DecimalField(
        max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))]
    )
    total_amount = models.DecimalField(
        max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))]
    )
    reference_number = models.CharField(
        max_length=100, blank=True, help_text="Invoice/PO number"
    )
    supplier = models.CharField(max_length=200, blank=True, help_text="Supplier name")
    project = models.CharField(max_length=200, blank=True, help_text="Project name")
    notes = models.TextField(blank=True, help_text="Additional notes")
    transaction_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-transaction_date']
        verbose_name = 'Material Transaction'
        verbose_name_plural = 'Material Transactions'

    def __str__(self):
        return f"{self.get_transaction_type_display()} - {self.material.name} ({self.quantity} {self.material.unit_of_measure})"

    def save(self, *args, **kwargs):
        """Auto-calculate total amount and update stock"""
        if not self.total_amount:
            self.total_amount = self.quantity * self.unit_price

        # Update material stock
        if self.transaction_type == 'in':
            self.material.current_stock += self.quantity
        elif self.transaction_type == 'out':
            self.material.current_stock -= self.quantity
        elif self.transaction_type == 'adjustment':
            # For adjustments, we need to handle differently
            pass

        # Save the material first
        self.material.save()

        super().save(*args, **kwargs)
