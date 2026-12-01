# Projeto A3 | Etapa 4 | UNIFACS

Sistema de gerenciamento de estacionamento, implementado em Python 3, sem bibliotecas externas.

## Execução
Abra um terminal nesta pasta e execute:

```bash
python estacionamento.py
```

## Testes automatizados

```bash
python -m unittest -v
```

Os 16 testes foram executados no ambiente de desenvolvimento e seus resultados estão em `resultados_testes.txt`.

## Regras
Capacidade inteira positiva, uma vaga por veículo, placa ativa única, horários no formato DD/MM/AAAA HH:MM, saída não anterior à entrada e nenhuma alteração de estado em operação inválida.

## Limites
Dados mantidos apenas em memória. Não há cobrança, reservas, sensores, leitura automática de placas nem banco de dados.
