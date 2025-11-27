from django.utils.translation import gettext_lazy as _
from wagtail import hooks
from wagtail.admin.menu import MenuItem
from django.urls import path, reverse
from django.utils.html import format_html
from django.contrib.auth import get_user_model
from django.shortcuts import render, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q

User = get_user_model()

@staff_member_required
def all_users_view(request):
    query = request.GET.get("q", "")
    users = User.objects.all().order_by("-date_joined")

    if query:
        users = users.filter(
            Q(username__icontains=query)
            | Q(email__icontains=query)
            | Q(phone_number__icontains=query)
            | Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
        )

    return render(request, "users/all_users.html", {"users": users, "query": query})


@staff_member_required
def user_detail_view(request, user_id):
    user = get_object_or_404(User, id=user_id)

    # Здесь можно подключить дополнительные данные, например:
    # orders = Order.objects.filter(user=user)
    orders = []  # пример-заглушка
    return render(request, "users/user_detail.html", {"user_obj": user, "orders": orders})


@hooks.register("register_admin_urls")
def register_admin_urls():
    return [
        path("allusers/", all_users_view, name="all_users"),
        path("allusers/<int:user_id>/", user_detail_view, name="user_detail"),
    ]


@hooks.register("register_admin_menu_item")
def register_allusers_menu_item():
    return MenuItem("All Users", reverse("all_users"), icon_name="user", order=100)
