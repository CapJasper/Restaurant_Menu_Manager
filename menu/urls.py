# menus/urls.py
from rest_framework import routers
from .views import CategoryViewSet, MenuItemViewSet, DashboardView
from django.urls import path, include

router = routers.DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'menu-items', MenuItemViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
]
