import unittest
from validar_ip import es_ip_valida # Importamos tu función del archivo anterior

class TestValidarIP(unittest.TestCase):

    def setUp(self):
        """Define los escenarios de prueba antes de ejecutar cada test."""
        self.ip_valida_clasica = "192.168.1.1"
        self.ip_valida_limite = "255.255.255.255"
        self.ip_valida_cero = "0.0.0.0"
        
        self.ip_octeto_excedido = "192.168.1.256"
        self.ip_con_letras = "192.168.1.abc"
        self.ip_menos_partes = "10.0.1"
        self.ip_mas_partes = "172.16.0.1.5"
        self.ip_cero_invalido = "192.168.01.1"

    def test_ips_validas(self):
        """Prueba que las direcciones IP correctas devuelvan True."""
        self.assertTrue(es_ip_valida(self.ip_valida_clasica))
        self.assertTrue(es_ip_valida(self.ip_valida_limite))
        self.assertTrue(es_ip_valida(self.ip_valida_cero))

    def test_ip_octeto_fuera_de_rango(self):
        """Prueba que falle si un octeto es mayor a 255[cite: 20]."""
        self.assertFalse(es_ip_valida(self.ip_octeto_excedido))

    def test_ip_con_caracteres_no_numericos(self):
        """Prueba que falle si contiene letras o caracteres especiales[cite: 20]."""
        self.assertFalse(es_ip_valida(self.ip_con_letras))

    def test_ip_estructura_incorrecta(self):
        """Prueba que fallen IPs con menos o más de 4 componentes[cite: 20]."""
        self.assertFalse(es_ip_valida(self.ip_menos_partes))
        self.assertFalse(es_ip_valida(self.ip_mas_partes))

    def test_ip_con_ceros_a_la_izquierda(self):
        """Prueba que rechace ceros no significativos a la izquierda."""
        self.assertFalse(es_ip_valida(self.ip_cero_invalido))

if __name__ == '__main__':
    unittest.main()