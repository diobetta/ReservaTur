from django.test import TestCase

from sistema.models import Cliente, Pacote, Reserva
from decimal import Decimal


class ClienteCRUDTest(TestCase):

    # Prepara um cliente antes de cada teste
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nome='Mariana',
            sobrenome='Almeida',
            email='mariana@example.com',
            telefone='21900000001',
            cpf='00000000001',
        )

    # C - Create
    def test_create(self):
        self.assertEqual(Cliente.objects.count(), 1)
        self.assertTrue(self.cliente.ativo)
        self.assertEqual(str(self.cliente), 'Mariana Almeida')

    # R - Read
    def test_read(self):
        cliente = Cliente.objects.get(cpf='00000000001')
        self.assertEqual(cliente.nome, 'Mariana')

    # U - Update
    def test_update(self):
        self.cliente.telefone = '21900000009'
        self.cliente.save()
        self.cliente.refresh_from_db()
        self.assertEqual(self.cliente.telefone, '21900000009')

    # D - Delete
    def test_delete(self):
        self.cliente.delete()
        self.assertEqual(Cliente.objects.count(), 0)

    # Teste de exclusão lógica
    def test_exclusao_logica(self):
        self.cliente.ativo = False
        self.cliente.save()
        self.assertEqual(Cliente.objects.filter(ativo=True).count(), 0)
        self.assertEqual(Cliente.objects.count(), 1)

class PacoteCRUDTest(TestCase):

    # Prepara um pacote antes de cada teste
    def setUp(self):
        self.pacote = Pacote.objects.create(
            nome='Caraiva - Refugio Baiano',
            destino='Caraiva - BA',
            descricao='Hospedagem e passeios',
            valor=Decimal('2890.00'),
            duracao_dias=5,
        )

    # C - Create
    def test_create(self):
        self.assertEqual(Pacote.objects.count(), 1)
        self.assertTrue(self.pacote.ativo)
        self.assertEqual(str(self.pacote), 'Caraiva - Refugio Baiano')

    # R - Read
    def test_read(self):
        pacote = Pacote.objects.get(pk=self.pacote.pk)
        self.assertEqual(pacote.destino, 'Caraiva - BA')

    # U - Update
    def test_update(self):
        self.pacote.valor = Decimal('2990.00')
        self.pacote.save()
        self.pacote.refresh_from_db()
        self.assertEqual(self.pacote.valor, Decimal('2990.00'))

    # D - Delete
    def test_delete(self):
        self.pacote.delete()
        self.assertEqual(Pacote.objects.count(), 0)

    # Teste de exclusao logica
    def test_exclusao_logica(self):
        self.pacote.ativo = False
        self.pacote.save()
        self.assertEqual(Pacote.objects.filter(ativo=True).count(), 0)
        self.assertEqual(Pacote.objects.count(), 1)
        
class ReservaCRUDTest(TestCase):

    # Prepara os registros antes de cada teste
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nome='Mariana',
            sobrenome='Almeida',
            email='mariana@example.com',
            telefone='21900000001',
            cpf='00000000001',
        )

        self.pacote = Pacote.objects.create(
            nome='Noronha - Paraiso Brasileiro',
            destino='Fernando de Noronha - PE',
            descricao='Hospedagem e passeios',
            valor=Decimal('6490.00'),
            duracao_dias=7,
        )

        self.reserva = Reserva.objects.create(
            cliente=self.cliente,
            pacote=self.pacote,
            quantidade_pessoas=2,
        )

    # C - Create
    def test_create(self):
        self.assertEqual(Reserva.objects.count(), 1)
        self.assertEqual(self.reserva.status, 'P')

    # R - Read
    def test_read(self):
        reserva = Reserva.objects.get(pk=self.reserva.pk)
        self.assertEqual(reserva.quantidade_pessoas, 2)

    # U - Update
    def test_update(self):
        self.reserva.status = 'C'
        self.reserva.save()
        self.reserva.refresh_from_db()
        self.assertEqual(self.reserva.status, 'C')
        self.assertEqual(self.reserva.get_status_display(), 'Confirmada')

    # D - Delete
    def test_delete(self):
        self.reserva.delete()
        self.assertEqual(Reserva.objects.count(), 0)
        self.assertEqual(Cliente.objects.count(), 1)
        self.assertEqual(Pacote.objects.count(), 1)

    # Teste dos relacionamentos
    def test_relacionamentos(self):
        self.assertEqual(self.reserva.cliente, self.cliente)
        self.assertEqual(self.reserva.pacote, self.pacote)

    # Teste de exclusao em cascata - Cliente
    def test_cascade_cliente(self):
        self.cliente.delete()
        self.assertEqual(Reserva.objects.count(), 0)
        self.assertEqual(Pacote.objects.count(), 1)

    # Teste de exclusao em cascata - Pacote
    def test_cascade_pacote(self):
        self.pacote.delete()
        self.assertEqual(Reserva.objects.count(), 0)
        self.assertEqual(Cliente.objects.count(), 1)