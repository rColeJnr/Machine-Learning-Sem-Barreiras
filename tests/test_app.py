"""Testes da app da aula 4. Requer o modelo gerado por `lecture 4 - model/modelo.ipynb`."""

from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

APP_DIR = Path(__file__).parent.parent / 'lecture 4 - model'

pytestmark = pytest.mark.skipif(not (APP_DIR / 'anime_linear_model.pkl').exists(),
                                reason='Rode modelo.ipynb primeiro para gerar o modelo')


@pytest.fixture(autouse=True)
def pasta_da_app(monkeypatch):
    # `streamlit run` coloca a pasta da app no sys.path (para `import features`); o AppTest não.
    monkeypatch.syspath_prepend(str(APP_DIR))


def score(at):
    return float(at.metric[0].value)


def test_anime_pre_estreia():
    at = AppTest.from_file(str(APP_DIR / 'app.py')).run()
    assert not at.exception
    assert 0 <= score(at) <= 10
    assert 'pré-estreia' in at.caption[0].value


def test_anime_ja_estreado_usa_favoritos():
    at = AppTest.from_file(str(APP_DIR / 'app.py')).run()
    at.toggle[0].set_value(True).run()
    at.number_input[-1].set_value(50).run()
    poucos = score(at)
    at.number_input[-1].set_value(50_000).run()
    assert not at.exception
    assert 'completo' in at.caption[0].value
    assert score(at) > poucos  # mais favoritos → nota prevista maior
