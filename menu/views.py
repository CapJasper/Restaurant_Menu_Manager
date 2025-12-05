from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from .models import Category, MenuItem
from .serializers import CategorySerializer, MenuItemSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class MenuItemViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.select_related('category').all()
    serializer_class = MenuItemSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(created_by=user)

# Dashboard simple API view
from django.db.models import Count, Avg
from rest_framework.views import APIView

class DashboardView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        total_items = MenuItem.objects.count()
        available = MenuItem.objects.filter(is_available=True).count()
        categories = Category.objects.count()
        avg_price = MenuItem.objects.aggregate(avg_price=Avg('price'))['avg_price'] or 0
        top_categories = Category.objects.annotate(item_count=Count('items')).order_by('-item_count')[:5]
        top_categories_data = [{'id': c.id, 'name': c.name, 'item_count': c.item_count} for c in top_categories]

        return Response({
            'total_items': total_items,
            'available_items': available,
            'categories': categories,
            'average_price': float(avg_price),
            'top_categories': top_categories_data,
        })

# Create your views here.
