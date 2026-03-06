"""
EXERCÍCIO PRÁTICO – PREDIÇÃO DE ALUGUEL
Disciplina: Introdução ao Machine Learning
Prof: Marco Rogério
Aula 02 | Tipos de Aprendizado em Machine Learning – 19/02/2026
"""

# 1. Importando as bibliotecas
import numpy as np
from sklearn.linear_model import LinearRegression

# 2. Criando o conjunto de dados
# X = [tamanho (m²), quartos, banheiros, garagem]
# y = preço do aluguel

X = np.array([
    [50, 1, 1, 0],   # 50m², 1 quarto, 1 banheiro, sem garagem
    [80, 2, 2, 1],   # 80m², 2 quartos, 2 banheiros, com garagem
    [120, 3, 2, 1],  # 120m², 3 quartos, 2 banheiros, com garagem
    [45, 1, 1, 0],   # 45m², 1 quarto, 1 banheiro, sem garagem
    [100, 3, 2, 1]   # 100m², 3 quartos, 2 banheiros, com garagem
], dtype=float)

y = np.array([1200, 2000, 3200, 1100, 2800], dtype=float)

print("Formato de X (amostras, variáveis):", X.shape)
print("Formato de y:", y.shape)

# 3. Criando e treinando o modelo
model = LinearRegression()
model.fit(X, y)

# 4. Mostrando a equação aprendida
print("\nCoeficientes do modelo:")
print("Tamanho:", model.coef_[0])
print("Quartos:", model.coef_[1])
print("Banheiros:", model.coef_[2])
print("Garagem:", model.coef_[3])
print("\nIntercepto:", model.intercept_)

# 5. Fazendo uma previsão
# Novo apartamento: 90m², 2 quartos, 2 banheiros, com garagem

novo_ap = np.array([[90, 2, 2, 1]])
previsao = model.predict(novo_ap)
print("\nPreço previsto para o novo apartamento: R$", round(previsao[0], 2))
