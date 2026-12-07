# 📝 Exercícios — Aula 1: Introdução ao Machine Learning

> Rode estes exercícios no notebook da aula (`introducao.ipynb`), numa célula nova no fim. Tente resolver antes de abrir a solução! 🙂

---

### Exercício 1 — Que tipo de problema é?

Para cada problema, diga se é **regressão**, **classificação** ou **aprendizado não supervisionado**:

1. Prever quantos litros de combustível um carro vai gastar numa viagem.
2. Decidir se uma transação de cartão de crédito é fraude ou não.
3. Agrupar músicas parecidas sem saber de antemão os gêneros.
4. Prever a temperatura de amanhã.
5. Reconhecer qual dígito (0 a 9) está escrito numa imagem.

<details>
<summary>Ver solução</summary>

1. **Regressão** — o resultado é um número (litros).
2. **Classificação** — duas categorias: fraude / não fraude.
3. **Não supervisionado** — não temos as respostas (os gêneros), só procuramos grupos.
4. **Regressão** — o resultado é um número (graus).
5. **Classificação** — dez categorias possíveis (0, 1, ..., 9).

</details>

---

### Exercício 2 — Quilômetros para milhas

Sem usar a fórmula, treine um modelo que aprenda a converter **quilômetros em milhas** a partir destes exemplos, e use-o para converter 42 km (uma maratona):

| km | 1 | 5 | 10 | 21 | 50 | 100 |
|---|---|---|---|---|---|---|
| milhas | 0.62 | 3.11 | 6.21 | 13.05 | 31.07 | 62.14 |

<details>
<summary>Ver solução</summary>

```python
import numpy as np
from sklearn.linear_model import LinearRegression

km = np.array([[1], [5], [10], [21], [50], [100]])
milhas = np.array([0.62, 3.11, 6.21, 13.05, 31.07, 62.14])

modelo_km = LinearRegression().fit(km, milhas)
print(f"Regra descoberta: milhas = km × {modelo_km.coef_[0]:.3f}")
print(f"42 km = {modelo_km.predict([[42]])[0]:.1f} milhas")
```

O modelo descobre ≈ 0.621, o fator real de conversão.

</details>

---

### Exercício 3 — E se os dados tiverem erros?

Na vida real, as medições nunca são perfeitas. Gere 50 temperaturas em Celsius, calcule os Fahrenheit **com um pequeno erro aleatório** (ruído) e treine o modelo. Ele ainda descobre algo perto de `1.8` e `32`?

*Dica:* `np.random.normal(0, 2, size=50)` gera 50 números aleatórios em volta de 0.

<details>
<summary>Ver solução</summary>

```python
import numpy as np
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(42)
celsius = rng.uniform(-20, 45, size=50)
fahrenheit = celsius * 1.8 + 32 + rng.normal(0, 2, size=50)  # medição com erro

modelo_ruido = LinearRegression().fit(celsius.reshape(-1, 1), fahrenheit)
print(f"Regra descoberta: F = C × {modelo_ruido.coef_[0]:.2f} + {modelo_ruido.intercept_:.2f}")
```

Os números ficam **perto** de 1.8 e 32, mas não exatos. Com mais dados (experimente `size=5000`) eles ficam ainda mais próximos: **mais dados → regras mais confiáveis**.

</details>
