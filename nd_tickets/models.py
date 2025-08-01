from django.db import models
from django.contrib.auth.models import User

from nd_users.models import NDUser


class Ticket(models.Model):
    STATUS = (
    ('open', 'Open'),
    ('in_progress', 'In Progress'),
    ('closed', 'Closed'),
    )
    PRIORITY = (
    ('low', 'Low'),
    ('medium', 'Medium'),
    ('high', 'High'),
    )

    title = models.CharField(max_length=100)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS, default='open')
    priority = models.CharField(max_length=20, choices=PRIORITY, default='medium')
    category = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    client = models.ForeignKey(NDUser, on_delete=models.CASCADE, related_name='tickets_created')
    technician = models.ForeignKey(NDUser, on_delete=models.SET_NULL, null=True, related_name='tickets_assigned')

    def __str__(self):
        return f"{self.title} - {self.status}"

class Comment(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name='comments')
    author = models.ForeignKey(NDUser, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment by{self.author.usernarme} on {self.ticket.title}"
