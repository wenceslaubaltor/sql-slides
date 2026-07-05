import streamlit as st
from slides import SLIDES
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Introdução ao SQL",
    page_icon="🗄️ ",
    layout="wide",
)

def aplicar_estilo():
    st.markdown("""
    <style>
        /* Esconder menu, botão Deploy e rodapé */
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}

        /* Reduzir padding do topo (o app começa mais alto) */
        .block-container {
            padding-top: 3rem;
            padding-bottom: 2rem;
            max-width: 1200px;
        }

        /* Títulos maiores e com mais peso */
        h1, h1 span, h1 a {
            font-size: 3rem !important;
            font-weight: 700 !important;
            color: #1e3a8a !important;  /* azul escuro */
            margin-bottom: 1.5rem !important;
        }

        h2, h2 span, h3, h3 span {
            color: #1e40af !important;
        }

        /* Texto do corpo mais confortável de ler à distância */
        .stMarkdown p, .stMarkdown li {
            font-size: 1.3rem;
            line-height: 1.7;
        }

        /* Botões de navegação mais discretos */
        .stButton button {
            background-color: transparent;
            border: 1px solid #cbd5e1;
            color: #475569;
        }
        .stButton button:hover {
            background-color: #f1f5f9;
            border-color: #94a3b8;
        }
    </style>
    """, unsafe_allow_html=True)

aplicar_estilo()

def atalhos_teclado():
    components.html("""
    <script>
    const doc = window.parent.document;

    doc.addEventListener('keydown', function(e) {
        // Ignora se o usuário estiver digitando em algum campo
        const tag = e.target.tagName;
        if (tag === 'INPUT' || tag === 'TEXTAREA') return;

        const botoes = doc.querySelectorAll('button');

        if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') {
            botoes.forEach(b => { if (b.innerText.includes('Próximo')) b.click(); });
        }
        if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
            botoes.forEach(b => { if (b.innerText.includes('Anterior')) b.click(); });
        }
    });
    </script>
    """, height=0)

atalhos_teclado()


# ---------- Estado ----------
if "slide_atual" not in st.session_state:
    st.session_state.slide_atual = 0

# ---------- Navegação ----------
def proximo():
    if st.session_state.slide_atual < len(SLIDES) - 1:
        st.session_state.slide_atual += 1

def anterior():
    if st.session_state.slide_atual > 0:
        st.session_state.slide_atual -= 1

# ---------- Renderização do slide atual ----------
SLIDES[st.session_state.slide_atual]()

# ---------- Barra de navegação ----------
st.write("---")
col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    st.button("◀ Anterior", on_click=anterior, use_container_width=True)
with col2:
    st.markdown(
        f"<p style='text-align:center'>Slide {st.session_state.slide_atual + 1} / {len(SLIDES)}</p>",
        unsafe_allow_html=True,
    )
with col3:
    st.button("Próximo ▶", on_click=proximo, use_container_width=True)

