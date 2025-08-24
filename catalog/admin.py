from django.contrib import admin
from .models import Category, ActiveSubstance, Manufacturer, Pharmacy, Medicine, MedicineSynonym, Stock
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 1

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "phone", "created_at", "is_paid")
    list_filter = ("is_paid", "created_at")
    search_fields = ("full_name", "phone")
    inlines = [OrderItemInline]


class StockInline(admin.TabularInline):
    model = Stock
    extra = 1
    autocomplete_fields = ["medicine"]


@admin.register(Pharmacy)
class PharmacyAdmin(admin.ModelAdmin):
    list_display = ("name", "city", "address", "phone")
    list_filter = ("city",)
    search_fields = ("name", "city", "address")
    inlines = [StockInline]


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ("name", "pharmacies_list")
    search_fields = ("name",)
    inlines = [StockInline]

    def pharmacies_list(self, obj):
        pharmacies = obj.stocks.all().select_related("pharmacy")
        return ", ".join(set(stock.pharmacy.name for stock in pharmacies)) or "—"
    pharmacies_list.short_description = "Аптеки"


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)


@admin.register(ActiveSubstance)
class ActiveSubstanceAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(Manufacturer)
class ManufacturerAdmin(admin.ModelAdmin):
    list_display = ("name", "country")
    search_fields = ("name", "country")


@admin.register(MedicineSynonym)
class MedicineSynonymAdmin(admin.ModelAdmin):
    list_display = ("medicine", "text")
    search_fields = ("text", "medicine__name")
    autocomplete_fields = ["medicine"]


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):
    list_display = ("pharmacy", "medicine", "price", "quantity", "sku")
    list_filter = ("pharmacy__city", "pharmacy__name")
    search_fields = ("medicine__name", "pharmacy__name")
    autocomplete_fields = ["pharmacy", "medicine"]
