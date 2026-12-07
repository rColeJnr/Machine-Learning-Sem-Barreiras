"""Aula 4 — Interface web do Preditor de Anime Score.

Antes, treine o modelo rodando o notebook `modelo.ipynb` (ele cria `anime_linear_model.pkl`).
Depois, abra a app:  streamlit run app.py
"""

from pathlib import Path
import pickle

import pandas as pd
import streamlit as st

from features import RATINGS, TOP_GENRES, TOP_THEMES, build_features

MODEL_PATH = Path(__file__).parent / 'anime_linear_model.pkl'


def pretty(name):
    """'theme_slice_of_life' -> 'Slice Of Life'"""
    return name.replace('theme_', '').replace('_', ' ').title()


@st.cache_resource
def load_models():
    with open(MODEL_PATH, 'rb') as file:
        return pickle.load(file)


st.set_page_config(page_title='Preditor de Anime Score', page_icon='🎬')
st.title('🎬 Preditor de Anime Score')
st.write('Descreva um anime e o modelo de Regressão Linear estima a nota no MyAnimeList (0–10).')

if not MODEL_PATH.exists():
    st.error('Modelo não encontrado. Rode primeiro o notebook `modelo.ipynb` nesta pasta.')
    st.stop()

models = load_models()

col1, col2 = st.columns(2)
with col1:
    episodes = st.number_input('Número de episódios', min_value=1, max_value=2000, value=12)
with col2:
    rating = st.selectbox('Classificação etária', RATINGS, index=RATINGS.index('PG-13'))

genres = st.multiselect('Gêneros', TOP_GENRES, format_func=pretty)
themes = st.multiselect('Temas', TOP_THEMES, format_func=pretty)

released = st.toggle(
    'O anime já estreou?',
    help='Se já estreou, podemos usar o número de favoritos — o que melhora muito a previsão, '
         'mas não está disponível para animes que ainda não foram lançados.',
)
favorites = 0
if released:
    favorites = st.number_input('Número de favoritos no MyAnimeList', min_value=0, value=300, step=50)

# Montar uma tabela com UMA linha, no mesmo formato do CSV de treino
row = {'episodes': episodes, 'favorites': favorites, 'rating': rating}
row.update({g: int(g in genres) for g in TOP_GENRES})
row.update({t: int(t in themes) for t in TOP_THEMES})
anime = pd.DataFrame([row])

key = 'full' if released else 'pre_release'
X = build_features(anime, use_favorites=released)[models[key]['columns']]
score = float(models[key]['model'].predict(X)[0])
score = min(max(score, 0.0), 10.0)  # uma regressão linear pode sair do intervalo 0–10

st.divider()
st.metric('Score previsto', f'{score:.2f}')
if released:
    st.caption('Modelo completo (com favoritos) — erro médio (MAE) ≈ 0.44 pontos.')
else:
    st.caption('Modelo pré-estreia (sem favoritos) — erro médio (MAE) ≈ 0.55 pontos. '
               'Prever antes da estreia é bem mais difícil!')
