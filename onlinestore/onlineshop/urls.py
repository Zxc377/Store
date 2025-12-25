from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileViewSet, CategoryListAPIView,
                    CategoryDetailAPIView, SubCategoryListAPIView,
                    SubCategoryDetailAPIView, ProductListAPIView,
                    ProductDetailAPIView, RegisterView ,LoginView,  LogoutView ,
                    ProductImageViewSet, ReviewViewSet,
                    CartViewSet, CartItemViewSet, SubCategoryListAPIView, SubCategoryDetailAPIView)


router = routers.DefaultRouter()
router.register('users', UserProfileViewSet)
router.register('product-images', ProductImageViewSet)
router.register('reviews', ReviewViewSet)


urlpatterns = [
    path('', include(router.urls)),
    path('products/', ProductListAPIView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailAPIView.as_view(), name='product-detail'),
    path('category/', CategoryListAPIView.as_view(), name='category-list'),
    path('category/<int:pk>/', CategoryDetailAPIView.as_view(), name='category-detail'),
    path('subcategory/', SubCategoryListAPIView.as_view(), name='subcategory-list'),
    path('subcategory/<int:pk>/', SubCategoryDetailAPIView.as_view(),name='subcategory-detail'),
    path('register/', RegisterView.as_view(), name='register') ,
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('cart/', CartViewSet.as_view(), name='cart_detail'),
    path('cart_items/', CartItemViewSet.as_view({'get':'list', 'post': 'create'})),
    path('cart_items/<int:pk>/', CartItemViewSet.as_view({'put': 'update', 'delete': 'destroy'}))

]