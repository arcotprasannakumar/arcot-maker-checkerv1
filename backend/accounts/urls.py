from django.urls import path

from .views import (
    AdminDashboardView,
    CheckerOptionsView,
    MeView,
    RegisterView,
    UserDetailView,
    UserListView,
    UserPasswordResetView,
)


urlpatterns = [
    path("me/", MeView.as_view(), name="auth-me"),
    path("register/", RegisterView.as_view(), name="auth-register"),
    path("users/", UserListView.as_view(), name="auth-users"),
    path("users/<int:user_id>/", UserDetailView.as_view(), name="auth-user-detail"),
    path(
        "users/<int:user_id>/reset-password/",
        UserPasswordResetView.as_view(),
        name="auth-user-reset-password",
    ),
    path("checker-options/", CheckerOptionsView.as_view(), name="auth-checker-options"),
    path("admin/dashboard/", AdminDashboardView.as_view(), name="auth-admin-dashboard"),
]
