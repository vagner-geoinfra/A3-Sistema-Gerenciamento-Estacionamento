"""Projeto A3 UNIFACS: gerenciamento de estacionamento em memória."""
from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Veiculo:
    placa: str
    modelo: str
    entrada: datetime
    vaga: int


class Estacionamento:
    def __init__(self, capacidade: int):
        if type(capacidade) is not int or capacidade <= 0:
            raise ValueError('A capacidade deve ser um inteiro positivo.')
        self.capacidade = capacidade
        self.vagas = {numero: None for numero in range(1, capacidade + 1)}
        self.veiculos_ativos = {}

    @staticmethod
    def _data_hora(valor: str) -> datetime:
        try:
            return datetime.strptime(valor, '%d/%m/%Y %H:%M')
        except (TypeError, ValueError) as erro:
            raise ValueError('Use data e hora no formato DD/MM/AAAA HH:MM.') from erro

    def registrar_entrada(self, placa: str, modelo: str, horario: str, vaga: int) -> str:
        if not isinstance(placa, str) or not placa.strip():
            raise ValueError('A placa é obrigatória.')
        if not isinstance(modelo, str) or not modelo.strip():
            raise ValueError('O modelo é obrigatório.')
        placa = placa.strip().upper()
        modelo = modelo.strip()
        entrada = self._data_hora(horario)
        if placa in self.veiculos_ativos:
            raise ValueError('A placa já possui entrada ativa.')
        if type(vaga) is not int or vaga not in self.vagas:
            raise ValueError('Vaga inexistente.')
        if self.vagas[vaga] is not None:
            raise ValueError('Vaga ocupada.')
        veiculo = Veiculo(placa, modelo, entrada, vaga)
        self.veiculos_ativos[placa] = veiculo
        self.vagas[vaga] = placa
        return f'Entrada confirmada: {placa}, vaga {vaga}.'

    def registrar_saida(self, placa: str, horario: str) -> str:
        if not isinstance(placa, str) or not placa.strip():
            raise ValueError('A placa é obrigatória.')
        placa = placa.strip().upper()
        saida = self._data_hora(horario)
        if placa not in self.veiculos_ativos:
            raise ValueError('Veículo não encontrado.')
        veiculo = self.veiculos_ativos[placa]
        if saida < veiculo.entrada:
            raise ValueError('A saída não pode anteceder a entrada.')
        self.vagas[veiculo.vaga] = None
        del self.veiculos_ativos[placa]
        return f'Saída confirmada: {placa}, vaga {veiculo.vaga} liberada.'

    def consultar(self) -> dict:
        ocupadas = len(self.veiculos_ativos)
        return {'capacidade': self.capacidade, 'ocupadas': ocupadas,
                'disponiveis': self.capacidade - ocupadas,
                'vagas': {n: ('LIVRE' if placa is None else f'OCUPADA ({placa})')
                          for n, placa in self.vagas.items()}}


def executar_menu() -> None:
    print('SISTEMA DE GERENCIAMENTO DE ESTACIONAMENTO')
    while True:
        try:
            capacidade = int(input('Informe a capacidade do estacionamento: '))
            sistema = Estacionamento(capacidade)
            break
        except ValueError as erro:
            print(f'Erro: {erro}')
    while True:
        print('\n1. Entrada | 2. Saída | 3. Consulta | 0. Encerrar')
        opcao = input('Opção: ').strip()
        try:
            if opcao == '1':
                placa = input('Placa: ')
                modelo = input('Modelo/tipo: ')
                horario = input('Entrada (DD/MM/AAAA HH:MM): ')
                vaga = int(input('Número da vaga: '))
                print(sistema.registrar_entrada(placa, modelo, horario, vaga))
            elif opcao == '2':
                placa = input('Placa: ')
                horario = input('Saída (DD/MM/AAAA HH:MM): ')
                print(sistema.registrar_saida(placa, horario))
            elif opcao == '3':
                dados = sistema.consultar()
                print(f"Capacidade: {dados['capacidade']} | Ocupadas: {dados['ocupadas']} | Disponíveis: {dados['disponiveis']}")
                for numero, estado in dados['vagas'].items():
                    print(f'Vaga {numero}: {estado}')
            elif opcao == '0':
                print('Sistema encerrado.')
                return
            else:
                print('Opção inválida.')
        except ValueError as erro:
            print(f'Operação recusada: {erro}')


if __name__ == '__main__':
    executar_menu()
