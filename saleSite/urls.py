from django.contrib import admin
from django.urls import path
from mysite import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.index),
    #path('addUser', views.addUser),
    path('signUp/', views.signUp),
    path('signIn/', views.signIn),
    path('account/', views.account),
    path('account/delete/', views.accountDelete),
    path("editProfile/", views.editProfile),
    path("product/<int:id>/", views.product),
    path("product/buy/<int:id>/", views.productBuy),
    path('product/add/', views.productAdd),
    path('product/edit/<int:id>/', views.productEdit),
    path('product/delete/<int:id>/', views.productDelete),
    path('product/<int:product_id>/comment/', views.commentAdd),
    path("cart/add/<int:id>/", views.addToCart),
    path('cart/', views.cart),
]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
    
'''
from mysite.models import Category
Category.objects.create(name="Одежда")
Category.objects.create(name="Техника")
Category.objects.create(name="Авто")
Category.objects.create(name="Недвижимость")
'''
