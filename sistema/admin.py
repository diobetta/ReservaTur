from django.contrib import admin
from sistema import models

@admin.register(models.Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'sobrenome', 'email', 'cpf', 'ativo',)
    search_fields = ('nome', 'sobrenome', 'cpf',)
    list_filter = ('ativo',)
    ordering = ('nome',)
    
@admin.register(models.Pacote)
class PacoteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nome', 'destino', 'valor', 'duracao_dias', 'ativo',)
    search_fields = ('nome', 'destino',)
    list_filter = ('ativo', 'destino',)
    ordering = ('nome',)

@admin.register(models.Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'pacote', 'data_reserva', 'quantidade_pessoas', 'status',)
    list_filter = ('status', 'pacote',)
    ordering = ('-data_reserva',)