from django.contrib import admin
from .models import Property, Unit

# @admin.register(Property) tells the admin to show the Property table.

# list_display picks which columns show in the list of buildings.

# UnitInline puts the units right on the building's edit page as a small table, so you can enter the whole rent roll in one place. 
# That works because of the ForeignKey from Unit to Property. extra = 1 adds one blank row ready to fill.

class UnitInline(admin.TabularInline):
    model = Unit
    extra = 1


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("address", "num_doors", "purchase_price")
    inlines = [UnitInline]
