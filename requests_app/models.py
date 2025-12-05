from django.db import models
from django.conf import settings

class UserRequest(models.Model):

    REQUEST_TYPES = (
        ('transaction', 'Money Transaction'),
        ('nird', 'NIRD Action Validation'),
        ('signals', 'Trading Signals Access'),
    )

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    request_type = models.CharField(max_length=20, choices=REQUEST_TYPES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    # Common fields for all requests
    message = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # Transaction-specific fields
    amount = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    transaction_kind = models.CharField(
        max_length=20,
        choices=(('deposit', 'Deposit'), ('withdraw', 'Withdraw')),
        null=True,
        blank=True
    )

    # NIRD files (proof)
    proof = models.FileField(upload_to="nird_proofs/", null=True, blank=True)

    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='reviewed_requests'
    )

    def __str__(self):
        return f"{self.user.username} - {self.request_type} - {self.status}"
