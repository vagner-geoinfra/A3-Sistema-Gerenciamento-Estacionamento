"""Testes automatizados do Projeto A3 usando unittest."""
import unittest
from estacionamento import Estacionamento

E = '16/11/2026 08:00'
S = '16/11/2026 09:00'


class TesteEstacionamento(unittest.TestCase):
    def setUp(self):
        self.sistema = Estacionamento(2)

    def entrada(self, placa='ABC1D23', vaga=1):
        return self.sistema.registrar_entrada(placa, 'Carro', E, vaga)

    def test_01_inicializacao(self):
        self.assertEqual(self.sistema.consultar()['disponiveis'], 2)

    def test_02_entrada_valida(self):
        self.entrada()
        self.assertEqual(self.sistema.consultar()['ocupadas'], 1)

    def test_03_placa_duplicada(self):
        self.entrada()
        with self.assertRaises(ValueError): self.entrada(vaga=2)
        self.assertEqual(self.sistema.consultar()['ocupadas'], 1)

    def test_04_vaga_ocupada(self):
        self.entrada()
        with self.assertRaises(ValueError): self.entrada('XYZ9A88', 1)
        self.assertEqual(self.sistema.consultar()['ocupadas'], 1)

    def test_05_saida_valida(self):
        self.entrada()
        self.sistema.registrar_saida('ABC1D23', S)
        self.assertEqual(self.sistema.consultar()['disponiveis'], 2)

    def test_06_saida_inexistente(self):
        with self.assertRaises(ValueError): self.sistema.registrar_saida('NADA', S)
        self.assertEqual(self.sistema.consultar()['ocupadas'], 0)

    def test_07_lotacao(self):
        self.entrada()
        self.entrada('XYZ9A88', 2)
        with self.assertRaises(ValueError): self.entrada('QWE1B22', 1)
        self.assertEqual(self.sistema.consultar()['disponiveis'], 0)

    def test_08_saida_anterior(self):
        self.entrada()
        with self.assertRaises(ValueError): self.sistema.registrar_saida('ABC1D23', '16/11/2026 07:00')
        self.assertEqual(self.sistema.consultar()['ocupadas'], 1)

    def test_09_consulta_consistente(self):
        self.entrada()
        dados = self.sistema.consultar()
        self.assertEqual(dados['ocupadas'] + dados['disponiveis'], dados['capacidade'])

    def test_10_capacidade_invalida(self):
        for capacidade in (0, -1, 2.5, True):
            with self.subTest(capacidade=capacidade):
                with self.assertRaises(ValueError): Estacionamento(capacidade)

    def test_11_vaga_inexistente(self):
        with self.assertRaises(ValueError): self.entrada(vaga=3)

    def test_12_placa_vazia(self):
        with self.assertRaises(ValueError): self.entrada(placa='  ')

    def test_13_modelo_vazio(self):
        with self.assertRaises(ValueError): self.sistema.registrar_entrada('ABC1D23', '', E, 1)

    def test_14_data_invalida(self):
        with self.assertRaises(ValueError): self.sistema.registrar_entrada('ABC1D23', 'Carro', 'hoje', 1)

    def test_15_normalizacao_placa(self):
        self.entrada(' abc1d23 ')
        self.assertIn('ABC1D23', self.sistema.veiculos_ativos)

    def test_16_saida_igual_entrada(self):
        self.entrada()
        self.sistema.registrar_saida('ABC1D23', E)
        self.assertEqual(self.sistema.consultar()['ocupadas'], 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
