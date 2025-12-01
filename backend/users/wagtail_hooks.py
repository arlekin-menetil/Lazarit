from wagtail import hooks
from wagtail.admin.menu import MenuItem

from django import forms
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth import get_user_model
from django.db.models import Q
from django.http import JsonResponse, HttpResponseBadRequest
from django.shortcuts import get_object_or_404, render
from django.template.loader import render_to_string
from django.urls import path, reverse
from django.utils.translation import gettext_lazy as _
import logging

logger = logging.getLogger(__name__)
User = get_user_model()


# ----------------------------
# ФОРМА
# ----------------------------
class UserForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"autocomplete": "new-password"}),
        required=False,
        label=_('Пароль (только при создании / смене)')
    )

    class Meta:
        model = User
        fields = ["username", "email", "first_name", "last_name", "is_courier", "is_staff"]

    def save(self, commit=True):
        user = super().save(commit=False)
        pwd = self.cleaned_data.get("password")
        if pwd:
            user.set_password(pwd)
        if commit:
            user.save()
        return user


# ----------------------------
# СПИСОК ПОЛЬЗОВАТЕЛЕЙ
# ----------------------------
@staff_member_required
def all_users_view(request):
    q = request.GET.get("q", "").strip()
    role = request.GET.get("role", "").strip()

    users = User.objects.all().order_by("-date_joined")

    if q:
        users = users.filter(
            Q(username__icontains=q)
            | Q(email__icontains=q)
            | Q(first_name__icontains=q)
            | Q(last_name__icontains=q)
        )

    if role == "admin":
        users = users.filter(is_superuser=True)
    elif role == "courier":
        users = users.filter(is_courier=True)
    elif role == "user":
        users = users.filter(is_superuser=False, is_courier=False)

    # AJAX — отдаём только строки таблицы
    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        html = render_to_string(
            "users/partials/users_table_rows.html",
            {"users": users},
            request=request,
        )
        return JsonResponse({"html": html})

    return render(request, "users/all_users.html", {"users": users, "query": q})


# ----------------------------
# ДОБАВЛЕНИЕ
# ----------------------------
@staff_member_required
def add_user_view(request):
    if request.method == "GET":
        form = UserForm()
        return render(request, "users/user_form.html", {"form": form, "form_mode": "add"})

    if request.method == "POST":
        try:
            form = UserForm(request.POST)
            if form.is_valid():
                form.save()
                return JsonResponse({"success": True})
            # валидные ошибки формы
            return JsonResponse({"success": False, "errors": form.errors}, status=400)
        except Exception as e:
            # логируем и возвращаем JSON с сообщением об ошибке
            logger.exception("Error in add_user_view")
            return JsonResponse({"success": False, "error": str(e)}, status=500)

    return HttpResponseBadRequest(_('Метод не разрешён'))


# ----------------------------
# РЕДАКТИРОВАНИЕ
# ----------------------------
@staff_member_required
def edit_user_view(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == "GET":
        form = UserForm(instance=user)
        return render(request, "users/user_form.html", {"form": form, "form_mode": "edit", "user_obj": user})

    if request.method == "POST":
        try:
            form = UserForm(request.POST, instance=user)
            if form.is_valid():
                form.save()
                return JsonResponse({"success": True})
            return JsonResponse({"success": False, "errors": form.errors}, status=400)
        except Exception as e:
            logger.exception("Error in edit_user_view")
            return JsonResponse({"success": False, "error": str(e)}, status=500)

    return HttpResponseBadRequest(_('Метод не разрешён'))


# ----------------------------
# УДАЛЕНИЕ
# ----------------------------
@staff_member_required
def delete_user_view(request, user_id):
    if request.method != "POST":
        return HttpResponseBadRequest(_('Метод не разрешён'))
    try:
        user = get_object_or_404(User, id=user_id)
        user.delete()
        return JsonResponse({"success": True})
    except Exception as e:
        logger.exception("Error in delete_user_view")
        return JsonResponse({"success": False, "error": str(e)}, status=500)


# ----------------------------
# ИНФОРМАЦИЯ О ПОЛЬЗОВАТЕЛЕ
# ----------------------------
@staff_member_required
def user_info_view(request, user_id):
    user = get_object_or_404(User, id=user_id)

    orders_count = 0
    courier_active_orders = 0
    courier_completed_orders = 0
    last_delivery = None

    try:
        from orders.models import Order  # модель заказов (опционально)
        orders_qs = Order.objects.filter(user_id=user.id)
        orders_count = orders_qs.count()

        if getattr(user, "is_courier", False):
            courier_completed_orders = Order.objects.filter(courier_id=user.id, status="delivered").count()
            courier_active_orders = Order.objects.filter(courier_id=user.id).exclude(status="delivered").count()
            last_order = Order.objects.filter(courier_id=user.id, status="delivered").order_by("-delivered_at").first()
            if last_order:
                last_delivery = last_order.delivered_at
    except Exception:
        # не критично — просто показываем мало данных
        logger.debug("orders not available or error while fetching orders", exc_info=True)

    html = render_to_string(
        "users/user_info_modal.html",
        {
            "u": user,
            "orders_count": orders_count,
            "courier_completed_orders": courier_completed_orders,
            "courier_active_orders": courier_active_orders,
            "last_delivery": last_delivery,
        },
        request=request,
    )
    return JsonResponse({"html": html})


# ----------------------------
# HOOKS
# ----------------------------
@hooks.register("register_admin_urls")
def register_admin_urls():
    return [
        path("allusers/", all_users_view, name="all_users"),
        path("allusers/add/", add_user_view, name="add_user"),
        path("allusers/<int:user_id>/edit/", edit_user_view, name="edit_user"),
        path("allusers/<int:user_id>/delete/", delete_user_view, name="delete_user"),
        path("allusers/<int:user_id>/info/", user_info_view, name="user_info"),
    ]


@hooks.register("register_admin_menu_item")
def register_allusers_menu_item():
    return MenuItem(_('Пользователи'), reverse("all_users"), icon_name="user", order=100)
