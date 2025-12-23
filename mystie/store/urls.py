from os.path import basename
from django.urls import path, include
from rest_framework import routers
from unicodedata import category

from .views import (UserProfileViewSet, CategoryListViewSet, CategoryDetailViewSet,
                    SubCategoryListViewSet, SubCategoryDetailViewSet,
                    ProductViewSet, ImageProductViewSet, ReviewViewSet,
                    CartViewSet, CarItemViewSet, FavoriteViewSet, FavoriteItemViewSet,
                    RegisterView, CustomLoginView, LogoutView)



router = routers.DefaultRouter()

router.register(r'user_profile', UserProfileViewSet, basename='user_profile')
router.register(r'product',ProductViewSet , basename='product')
router.register(r'image_product',ImageProductViewSet , basename='image_product')
router.register(r'review',ReviewViewSet , basename='review')



urlpatterns = [
    path('', include(router.urls)),

    path('register/', RegisterView.as_view(),name='register_list'),
    path('login/', CustomLoginView.as_view(),name='login_list'),
    path('logout/', LogoutView.as_view(), name='logout_list'),

    path('category/', CategoryListViewSet.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailViewSet.as_view(), name='category_detail'),

    path('subcategory/', SubCategoryListViewSet.as_view(), name='subcategory=list'),
    path('subcategory/<int:pk>', SubCategoryDetailViewSet.as_view(), name='subcategory-detail'),

    path('cart/', CartViewSet.as_view({'get': 'retrieve'}), name='cart_detail'),

    path('cart_items/', CartViewSet.as_view({'get': 'list', 'post': 'create'}), name='cart_item_list'),
    path('cart_items/<int:pk>/', CarItemViewSet.as_view({'put': 'update', 'delete': 'destroy'})),

    path('favorite/', FavoriteViewSet.as_view({'get': 'retrieve'}), name='favorite_detail'),

    path('favorite_items/', FavoriteItemViewSet.as_view({'get': 'list', 'post': 'create'}), name='favorite_item_list'),
    path('favorite_items/<int:pk>/', FavoriteItemViewSet.as_view({'put': 'update', 'delete': 'destroy'})),


]
