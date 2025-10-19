from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from recipes.views import RecipeViewSet, CommentViewSet

router = routers.DefaultRouter()
router.register(r'recipes', RecipeViewSet)
router.register(r'comments', CommentViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
