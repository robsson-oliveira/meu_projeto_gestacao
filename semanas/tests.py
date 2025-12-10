from django.test import TestCase
from .models import SemanaInfo

class SemanaTests(TestCase):
    def test_lista_vazia(self):
        resp = self.client.get('/')
        self.assertEqual(resp.status_code, 200)

    def test_api_semanas(self):
        SemanaInfo.objects.create(semana=10, nutrientes='X', tamanho_bebe='Y', desenvolvimento='Z', sintomas='W')
        resp = self.client.get('/api/semanas/')
        self.assertEqual(resp.status_code, 200)