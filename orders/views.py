from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView

from .forms import OrderForm
from .models import Order


class OrderListView(LoginRequiredMixin, ListView):
    """Список заказов"""

    model = Order
    template_name = "orders/order_list.html"
    context_object_name = "orders"

    def get_queryset(self):
        queryset = Order.objects.all()

        if not self.request.user.is_staff:
            queryset = queryset.filter(user=self.request.user)

        status = self.request.GET.get("status")
        if status:
            queryset = queryset.filter(status=status)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["statuses"] = Order.Status.choices
        context["current_status"] = self.request.GET.get("status", "")
        return context


class OrderDetailView(LoginRequiredMixin, DetailView):
    """Просмотр заказа"""

    model = Order
    template_name = "orders/order_detail.html"
    context_object_name = "order"

    def get_queryset(self):
        queryset = Order.objects.all()

        if not self.request.user.is_staff:
            queryset = queryset.filter(user=self.request.user)
        return queryset


class OrderCreateView(LoginRequiredMixin, CreateView):
    """Создание заказа"""

    model = Order
    form_class = OrderForm
    template_name = "orders/order_form.html"
    success_url = reverse_lazy("order_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        messages.success(self.request, "Заказ успешно создан!")
        return super().form_valid(form)
