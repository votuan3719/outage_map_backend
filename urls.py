from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from . import views

urlpatterns = [
    path('', views.outage_map, name='outage_map'),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/sign-up/', views.sign_up, name='sign_up'),
    path('api/login/', views.login, name='login'),
    path('api/post-obstacle/', views.post_obstacle, name='post_obstacle'),
    path('api/post-outage/', views.post_outage, name='post_outage'),
    path('api/post-flood/', views.post_flood, name='post_flood'),
    path('api/get-user-homes/', views.get_user_homes, name='get_user_homes'),
    path('api/change-status/', views.change_status, name='change_status'),
    path('api/get-outages/', views.get_outages, name='get_outages'),
    path('api/get-obstacles/', views.get_obstacles, name='get_obstacles'),
    path('api/get-floods/', views.get_floods, name='get_floods'),
    path('api/user/update/', views.update_user_info, name='update_user_info'),
    path('api/user/info/', views.get_user_info, name='get_user_info'),
    path('api/vote-marker/', views.vote_marker, name='vote_marker'),
    path('api/get-marker-votes/', views.get_marker_votes, name='get_marker_votes'),
    path('api/delete-marker/', views.delete_marker, name='delete_marker'),
    path('api/get-home-outage/<int:home_id>/', views.get_home_outage, name='get_home_outage'),
    path('api/delete-home/<int:home_id>/', views.delete_home, name='delete_home'),
]