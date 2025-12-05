from django.urls import path
from . import views

urlpatterns = [
    path('wallet/', views.get_wallet),
    path('transaction/', views.create_transaction),
    path('request-vip/', views.request_vip),
    path('request-signal/', views.request_signal_access),

    # Manager routes
    path('approve-transaction/<int:trx_id>/', views.approve_transaction),
    path('approve-vip/<int:req_id>/', views.approve_vip),
    path('approve-signal/<int:req_id>/', views.approve_signal_access),
]
