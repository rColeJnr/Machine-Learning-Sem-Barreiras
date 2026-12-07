# 📝 Exercícios — Aula 7: Coletando os Seus Próprios Dados

> Rode estes exercícios no notebook da aula (`coleta_de_dados.ipynb`), **depois de rodar todas as células**.

---

### Exercício 1 — Mais um campo

A API também devolve a **duração** de cada episódio (campo `duration`, ex.: `"24 min per ep"`). Crie uma função `extrair_com_duracao` que acrescenta esse campo, e teste-a com o anime `anime` do início do notebook.

<details>
<summary>Ver solução</summary>

```python
def extrair_com_duracao(anime):
    linha = extrair(anime)
    linha['duracao'] = anime.get('duration')
    return linha

extrair_com_duracao(anime)['duracao']
```

Desafio extra: transforme `"24 min per ep"` num número (`24`) com `str.extract(r'(\d+) min')`.

</details>

---

### Exercício 2 — Demografia

A coluna `demografia` indica o público-alvo (Shounen, Seinen, Shoujo, ...). Quantos animes há de cada demografia e qual a nota média de cada uma?

<details>
<summary>Ver solução</summary>

```python
demo = df['demografia'].fillna('').replace('', 'Nenhuma')
print(df.groupby(demo)['score'].agg(['mean', 'count']).sort_values('count', ascending=False).round(2))
```

</details>

---

### Exercício 3 — Uma amostra diferente

Na etapa 1 da coleta, mude o pedido da lista para ordenar os animes por **nota** (`'order_by': 'score'`) em vez de por membros. Antes de coletar: que tipo de **viés** essa amostra teria? Seria uma boa ideia treinar um modelo só com ela?

<details>
<summary>Ver solução</summary>

Basta trocar `'order_by': 'members'` por `'order_by': 'score'` no pedido da etapa 1, `pedir('anime', {...})` (e mudar `ARQUIVO` para outro nome, para não misturar com a coleta anterior).

Seria uma **má ideia** treinar só com esses dados: teríamos apenas os animes com as **melhores notas**. O modelo nunca veria um anime fraco e acharia que todos os animes têm nota alta — um exemplo extremo de **viés de amostragem**. Para treinar um bom modelo, a amostra deve parecer-se com os animes para os quais queremos fazer previsões.

</details>
