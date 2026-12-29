from django.db import models
from decimal import Decimal

# Create your models here.

class Property(models.Model):

    # Property: one row per building (price, purchase costs, financing, and annual expenses).
    
    # Unit: your rent roll many units linked to one Property with a ForeignKey.

    # Basic info
    address = models.CharField(max_length=255)
    num_doors = models.PositiveIntegerField(default=1)
    purchase_price = models.DecimalField(max_digits=12, decimal_places=2)

    # Purchase costs
    appraisal_fee = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    legal_fees = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    inspection_fee = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    land_transfer_tax = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    financing_fees = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))

    # Income & vacancy
    other_annual_income = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    vacancy_rate = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("2.00"))

    # Financing
    down_payment_pct = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("15.00"))
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("4.50"))
    amortization_years = models.PositiveIntegerField(default=25)

    # Annual operating expenses
    property_taxes = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    insurance = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    utilities = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    maintenance = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    management_pct = models.DecimalField(max_digits=5, decimal_places=2, default=Decimal("5.00"))
    other_expenses = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))

    created_at = models.DateTimeField(auto_now_add=True)

    # Meta holds settings about the model (the table) itself, not its columns.
    # Human-readable plural name shown in the Django admin.
    # By default Django adds an "s" ("Propertys"), so we set it ourselves.
    class Meta:
        verbose_name_plural = "properties"

    def __str__(self):
        return f"{self.address} ({self.num_doors} doors)"


class Unit(models.Model):

    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="units")
    unit_label = models.CharField(max_length=50)
    bedrooms = models.PositiveIntegerField(default=1)
    monthly_rent = models.DecimalField(max_digits=8, decimal_places=2)
    is_occupied = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.unit_label} - ${self.monthly_rent}/mo"