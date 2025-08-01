from django.http import HttpResponse
from .models import Ticket

def ticket_list(request):
    tickets = Ticket.objects.all()
    output = '\n'.join([f"{t.id} - {t.title} ({t.status})" for t in tickets])
    return HttpResponse(output or "No tickets found")