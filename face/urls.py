from django.urls import path
from face import views

urlpatterns = [
    path('', views.indexView, name="home"),
    path('login', views.loginView, name="login"),
    path('register', views.registerView, name="register"),
    path('logout', views.logoutView, name="logout"),
    path('prediction', views.predictionView, name="prediction"),
]
