# Predição de Aluguel com Regressão Linear

Exercício prático da disciplina **Introdução ao Machine Learning**, ministrada pelo Prof. Marco Rogério.

**Aula 02** — Tipos de Aprendizado em Machine Learning • 19/02/2026

---

## Descrição

Este projeto implementa um modelo de **Regressão Linear** para prever o preço de aluguel de apartamentos com base em características como:

- Tamanho (m²)
- Número de quartos
- Número de banheiros
- Possui garagem (sim/não)

## Estrutura do Projeto

```
marco/
├── README.md
├── requirements.txt
└── exercicio_predicao_aluguel.py
```

## Requisitos

- Python 3.7+
- NumPy
- scikit-learn

## Instalação

```bash
# Clone o repositório (ou baixe os arquivos)
git clone https://github.com/GabrielHolandaCosta/machineLearning.git
cd machineLearning

# Instale as dependências
pip install -r requirements.txt
```

## Como Executar

```bash
python exercicio_predicao_aluguel.py
```

## O que o Script Faz

1. **Importa as bibliotecas** — NumPy e LinearRegression do scikit-learn
2. **Cria o conjunto de dados** — 5 apartamentos com suas características e preços de aluguel
3. **Treina o modelo** — Ajusta a regressão linear aos dados
4. **Exibe a equação aprendida** — Coeficientes e intercepto
5. **Faz uma previsão** — Estima o aluguel de um apartamento de 90m², 2 quartos, 2 banheiros, com garagem

## Dados de Exemplo

| Tamanho (m²) | Quartos | Banheiros | Garagem | Aluguel (R$) |
|--------------|---------|-----------|---------|--------------|
| 50           | 1       | 1         | 0       | 1.200        |
| 80           | 2       | 2         | 1       | 2.000        |
| 120          | 3       | 2         | 1       | 3.200        |
| 45           | 1       | 1         | 0       | 1.100        |
| 100          | 3       | 2         | 1       | 2.800        |

## Licença

Projeto acadêmico para fins educacionais.
