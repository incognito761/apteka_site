from django.db import models
from django.core.validators import MinValueValidator
from django.contrib.auth.models import User


class Timestamped(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class Category(Timestamped):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class ActiveSubstance(Timestamped):
    name = models.CharField(max_length=160, unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Manufacturer(Timestamped):
    name = models.CharField(max_length=160, unique=True)
    country = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Pharmacy(Timestamped):
    name = models.CharField(max_length=160)
    city = models.CharField(max_length=120)
    address = models.CharField(max_length=220)
    phone = models.CharField(max_length=80, blank=True)

    class Meta:
        ordering = ["city", "name"]
        unique_together = ("name", "address")

    def __str__(self):
        return f"{self.name} — {self.city}"


class Medicine(Timestamped):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    pharmacy = models.ForeignKey(
        Pharmacy,
        on_delete=models.CASCADE,
        related_name="medicines",
        null=True,  # временно
        blank=True
    )

    class Meta:
        ordering = ["name"]
        indexes = [
            models.Index(fields=["name"]),
        ]
        unique_together = ("name", "pharmacy")

    def __str__(self):
        return self.name


class MedicineSynonym(Timestamped):
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name='synonyms')
    text = models.CharField(max_length=200)

    class Meta:
        unique_together = ("medicine", "text")
        indexes = [models.Index(fields=["text"])]

    def __str__(self):
        return self.text


class Stock(Timestamped):
    pharmacy = models.ForeignKey(Pharmacy, on_delete=models.CASCADE, related_name='stocks')
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name='stocks')
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    quantity = models.PositiveIntegerField(default=0)
    sku = models.CharField(max_length=64, blank=True)

    class Meta:
        unique_together = ("pharmacy", "medicine")
        indexes = [
            models.Index(fields=["price"]),
            models.Index(fields=["quantity"]),
        ]

    def __str__(self):
        return f"{self.pharmacy} | {self.medicine} — {self.price}₸ x{self.quantity}"

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    full_name = models.CharField(max_length=255, verbose_name="ФИО")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    address = models.TextField(verbose_name="Адрес доставки")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    is_paid = models.BooleanField(default=False, verbose_name="Оплачен")

    @property
    def total_price(self):
        return sum(item.total_price for item in self.items.all())

    def __str__(self):
        return f"Заказ №{self.id} от {self.full_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name="items", on_delete=models.CASCADE)
    product = models.ForeignKey("Medicine", on_delete=models.CASCADE, verbose_name="Лекарство")
    quantity = models.PositiveIntegerField(default=1, verbose_name="Количество")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена за единицу")

    @property
    def total_price(self):
        return self.quantity * self.price

    def __str__(self):
        return f"{self.product} × {self.quantity}"


class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="cart")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    @property
    def price(self):
        stock = Stock.objects.filter(medicine=self.medicine).first()
        return stock.price if stock else 0