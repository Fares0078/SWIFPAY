from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_request),
    path('review/<int:request_id>/', views.review_request),
]
