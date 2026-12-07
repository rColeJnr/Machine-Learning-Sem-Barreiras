# 🌐 Aula 7: Coletando os Seus Próprios Dados

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%207%20-%20coleta%20de%20dados/coleta_de_dados.ipynb)

O modelo pré-estreia não sabe **qual estúdio** fez o anime, **de onde vem a história** nem **o ano**. Nesta aula vamos buscar essas informações do MyAnimeList através da API [jikan-edge](https://github.com/LucasHenriqueDiniz/jikan-edge).

- O que é uma API; o formato JSON
- Pedidos HTTP com `requests`
- Coleta em duas etapas: lista de animes (paginação) + detalhes de cada um
- Limites de uso (*rate limits*), erros temporários e novas tentativas
- Transformar JSON numa tabela e guardar em cache (`anime_jikan.csv`)
- Os novos atributos melhoram o modelo?
- Viés de amostragem e coleta responsável

| Arquivo | Conteúdo |
|---|---|
| `coleta_de_dados.ipynb` | O notebook da aula |
| `exercicios.md` | Exercícios com soluções |

> ℹ️ Esta aula precisa de **acesso à internet**. A coleta de 400 animes demora entre 8 e 20 minutos (a API permite 60 pedidos por minuto, e cada anime ainda não guardado em cache demora alguns segundos). Por padrão (`RECOLETAR = True`) cada aluno coleta os seus próprios dados. Os dados ficam salvos em `anime_jikan.csv`; depois da primeira coleta, mude para `RECOLETAR = False` para reaproveitar o arquivo sem chamar a API de novo.
