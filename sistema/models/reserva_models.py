from django.db import models
from django.utils import timezone

from .cliente_models import Cliente
from .pacote_models import Pacote

class Reserva(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    pacote = models.ForeignKey(Pacote, on_delete=models.CASCADE)
    data_reserva = models.DateTimeField(default=timezone.now)
    quantidade_pessoas = models.IntegerField()
    status = models.CharField(
        max_length=1,
        default='P',
        choices=[
            ('P', 'Pendente'),
            ('C', 'Confirmada'),
            ('X', 'Cancelada'),
            ('R', 'Realizada'),
        ]
    )
    observacao = models.TextField(blank=True)
    
    def __str__(self):
        return f'{self.cliente} - {self.pacote}'