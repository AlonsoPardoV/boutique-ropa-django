from decimal import Decimal
from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token
from .models import Prenda

URL = '/api/prendas/'

VALIDA = {
    'nombre': 'Polera básica',
    'categoria': 'Polera',
    'talla': 'M',
    'color': 'Negro',
    'precio': 12990,
    'stock': 10,
    'marca': 'Zara',
    'descripcion': 'Algodón',
}


class PrendaApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

        # Crear usuario de prueba
        self.usuario = User.objects.create_user(
            username='usuario_prueba',
            password='Prueba12345'
        )

        # Crear token para el usuario
        self.token = Token.objects.create(user=self.usuario)

        # Autenticar las solicitudes de la API
        self.client.credentials(
            HTTP_AUTHORIZATION='Token ' + self.token.key
        )

        # Cliente independiente para las pruebas web
        self.web_client = APIClient()

        self.prenda = Prenda.objects.create(
            nombre='Jeans', categoria='Pantalón', talla='L', color='Azul',
            precio=Decimal('29990'), stock=5, marca='Levis'
        )

    # --- AUTENTICACIÓN ---
    def test_api_sin_token_rechazada(self):
        cliente = APIClient()
        r = cliente.get(URL)
        self.assertEqual(r.status_code, 401)

    def test_api_con_token_invalido_rechazada(self):
        cliente = APIClient()
        cliente.credentials(
            HTTP_AUTHORIZATION='Token token_invalido'
        )
        r = cliente.get(URL)
        self.assertEqual(r.status_code, 401)

    def datos(self, **cambios):
        return {**VALIDA, **cambios}

    # --- GET ---
    def test_listar(self):
        r = self.client.get(URL)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(r.json()), 1)

    def test_detalle(self):
        r = self.client.get(f'{URL}{self.prenda.id}/')
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json()['nombre'], 'Jeans')

    def test_detalle_inexistente(self):
        self.assertEqual(self.client.get(f'{URL}999/').status_code, 404)

    # --- POST ---
    def test_crear(self):
        r = self.client.post(URL, VALIDA, format='json')
        self.assertEqual(r.status_code, 201)
        self.assertEqual(Prenda.objects.count(), 2)

    def test_crear_sin_descripcion(self):
        datos = self.datos()
        del datos['descripcion']
        self.assertEqual(self.client.post(URL, datos, format='json').status_code, 201)

    def test_crear_texto_con_espacios_se_recorta(self):
        r = self.client.post(URL, self.datos(nombre='  Polera  '), format='json')
        self.assertEqual(r.status_code, 201)
        self.assertEqual(r.json()['nombre'], 'Polera')

    def test_campo_obligatorio_faltante(self):
        for campo in ['nombre', 'categoria', 'talla', 'color', 'precio', 'stock', 'marca']:
            datos = self.datos()
            del datos[campo]
            r = self.client.post(URL, datos, format='json')
            self.assertEqual(r.status_code, 400, campo)
            self.assertIn(campo, r.json())

    def test_valores_invalidos(self):
        invalidos = [
            ('nombre', ''), ('nombre', '   '), ('nombre', 'ab'), ('nombre', 'a' * 61),
            ('nombre', 123), ('nombre', None),
            ('categoria', 'Juguete'), ('categoria', ''),
            ('talla', 'XXL'), ('talla', 'm'), ('talla', ''),
            ('color', 'a'), ('color', '   '), ('color', 'a' * 31),
            ('precio', 0), ('precio', -1), ('precio', 1000001), ('precio', 99999999999),
            ('precio', 'abc'), ('precio', 'Infinity'), ('precio', 'NaN'),
            ('precio', True), ('precio', 100.5), ('precio', None),
            ('stock', -1), ('stock', 10000), ('stock', 1.5), ('stock', '1.5'),
            ('stock', 'abc'), ('stock', True), ('stock', None),
            ('marca', 'a'), ('marca', '  '), ('marca', 'a' * 31),
            ('descripcion', 'a' * 501), ('descripcion', 123),
        ]
        for campo, valor in invalidos:
            r = self.client.post(URL, self.datos(**{campo: valor}), format='json')
            self.assertEqual(r.status_code, 400, f'{campo}={valor!r}')
            self.assertIn(campo, r.json(), f'{campo}={valor!r}')
        self.assertEqual(Prenda.objects.count(), 1)

    def test_limites_validos(self):
        for campo, valor in [('nombre', 'abc'), ('nombre', 'a' * 60), ('precio', 1),
                             ('precio', 1000000), ('stock', 0), ('stock', 9999),
                             ('talla', 'XS'), ('talla', '2XL'), ('descripcion', 'a' * 500)]:
            r = self.client.post(URL, self.datos(**{campo: valor}), format='json')
            self.assertEqual(r.status_code, 201, f'{campo}={valor!r}')

    def test_campo_extra_rechazado(self):
        r = self.client.post(URL, self.datos(admin=True), format='json')
        self.assertEqual(r.status_code, 400)
        self.assertIn('admin', r.json())

    def test_id_enviado_rechazado(self):
        r = self.client.post(URL, self.datos(id=50), format='json')
        self.assertEqual(r.status_code, 400)

    def test_json_malformado(self):
        r = self.client.post(URL, '{"nombre": ', content_type='application/json')
        self.assertEqual(r.status_code, 400)

    def test_json_no_objeto(self):
        r = self.client.post(URL, [1, 2], format='json')
        self.assertEqual(r.status_code, 400)

    def test_content_type_no_json(self):
        r = self.client.post(URL, 'x=1', content_type='text/plain')
        self.assertEqual(r.status_code, 415)

    # --- PUT ---
    def test_actualizar(self):
        r = self.client.put(f'{URL}{self.prenda.id}/', self.datos(stock=3), format='json')
        self.assertEqual(r.status_code, 200)
        self.prenda.refresh_from_db()
        self.assertEqual(self.prenda.stock, 3)

    def test_actualizar_invalido(self):
        r = self.client.put(f'{URL}{self.prenda.id}/', self.datos(stock=-5), format='json')
        self.assertEqual(r.status_code, 400)
        self.prenda.refresh_from_db()
        self.assertEqual(self.prenda.stock, 5)

    def test_actualizar_incompleto(self):
        r = self.client.put(f'{URL}{self.prenda.id}/', {'stock': 3}, format='json')
        self.assertEqual(r.status_code, 400)

    def test_actualizar_inexistente(self):
        self.assertEqual(self.client.put(f'{URL}999/', VALIDA, format='json').status_code, 404)

    def test_patch_no_permitido(self):
        r = self.client.patch(f'{URL}{self.prenda.id}/', {'stock': 3}, format='json')
        self.assertEqual(r.status_code, 405)

    # --- DELETE ---
    def test_eliminar(self):
        r = self.client.delete(f'{URL}{self.prenda.id}/')
        self.assertEqual(r.status_code, 204)
        self.assertEqual(Prenda.objects.count(), 0)

    def test_eliminar_inexistente(self):
        self.assertEqual(self.client.delete(f'{URL}999/').status_code, 404)

    ## --- CRUD web sigue funcionando ---
    def test_crud_web_intacto(self):
        self.web_client.force_login(self.usuario)
        r = self.web_client.get('/prendas/')
        self.assertEqual(r.status_code, 200)
