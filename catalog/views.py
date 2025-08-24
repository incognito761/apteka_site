from django.shortcuts import render,redirect, get_object_or_404
from .models import Medicine, Pharmacy
from django.db.models import Q
from .models import Order
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, authenticate
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
from .models import CartItem, OrderItem

def search(request):
    query = request.GET.get("q")
    medicines = Medicine.objects.all()
    if query:
        medicines = medicines.filter(name__icontains=query)

    return render(request, "catalog/search_results.html", {"medicines": medicines})

def index(request):
    query = request.GET.get("q", "")
    medicines = Medicine.objects.all()
    if query:
        medicines = medicines.filter(Q(name__icontains=query))
    return render(request, "catalog/index.html", {
        "medicines": medicines,
        "query": query,
    })

def medicine_detail(request, pk):
    medicine = get_object_or_404(Medicine, pk=pk)
    return render(request, "catalog/medicine_detail.html", {"medicine": medicine})

def pharmacy_detail(request, pk):
    pharmacy = get_object_or_404(Pharmacy, pk=pk)
    return render(request, "catalog/pharmacy_detail.html", {"pharmacy": pharmacy})

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'catalog/order_detail.html', {'order': order})

def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id)
    return render(request, "catalog/order_success.html", {"order": order})

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("catalog:index")
    else:
        form = UserCreationForm()
    return render(request, "catalog/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("catalog:index")
    else:
        form = AuthenticationForm()
    return render(request, "catalog/login.html", {"form": form})

def logout_view(request):
    logout(request)
    return redirect("catalog:index")

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "catalog/my_orders.html", {"orders": orders})


@login_required
def create_order(request):
    cart_items = CartItem.objects.filter(user=request.user)

    if not cart_items.exists():
        return redirect("catalog:index")

    if request.method == "POST":
        order = Order.objects.create(
            user=request.user,
            full_name=request.POST.get("full_name"),
            phone=request.POST.get("phone"),
            address=request.POST.get("address"),
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.medicine,
                quantity=item.quantity,
                price=item.price,
            )

        cart_items.delete()

        return redirect("catalog:order_success", order_id=order.pk)
    return render(request, "catalog/create_order.html", {"cart_items": cart_items})