import streamlit as st
import pandas as pd

# ============================================================
# Cada função abaixo renderiza um slide.
# Nesta etapa criamos só os "esqueletos" (título + placeholder).
# Nas próximas etapas, preenchemos o conteúdo real.
# ============================================================

def slide_01_capa():
    esq, meio, dir = st.columns([1, 2, 1])
    with meio:
        st.write("")
        st.write("")
        st.title("Introdução ao SQL")
        st.subheader("Consultando bancos de dados relacionais")
        st.write("")
        st.markdown("**Prof. [Seu Nome]**")
        st.caption("Curso de [Disciplina] — 2026")

# --- Slide 2: Agenda (mostra uso de colunas + listas) ---
def slide_02_agenda():
    st.title("Agenda")
    st.write("")
    esq, dir = st.columns(2)
    with esq:
        st.markdown("""
        ### Parte 1 — Conceitos
        - O que é SQL
        - Bancos relacionais
        - Tabelas, chaves e tipos
        """)
    with dir:
        st.markdown("""
        ### Parte 2 — Prática
        - `SELECT`, `WHERE`, `ORDER BY`
        - Agregações (`GROUP BY`)
        - Junções (`JOIN`)
        """)

def slide_03_o_que_e_sql():
    st.title("O que é SQL?")
    st.markdown("""
    - **SQL** = *Structured Query Language*
    - Linguagem padrão para bancos de dados **relacionais**
    - Criada nos anos 1970 na IBM
    """)

def slide_04_para_que_serve():
    st.title("Para que serve?")
    st.markdown("*(conteúdo em construção)*")

def slide_05_bancos_relacionais():
    st.title("Bancos de dados relacionais")
    st.markdown("*(conteúdo em construção)*")

# --- Slide 6: Anatomia de uma tabela (usa st.table + info) ---
def slide_06_anatomia_tabela():
    st.title("Anatomia de uma tabela")
    st.markdown("Cada **tabela** tem colunas (atributos) e linhas (registros):")

    df = pd.DataFrame({
        "id":       [1, 2, 3],
        "nome":     ["Ana", "Bruno", "Carla"],
        "curso":    ["ADS", "Eng. Comp.", "SI"],
        "matricula": [2024001, 2024002, 2024003],
    })
    st.table(df)

    st.info("💡 Cada **coluna** tem um tipo fixo (número, texto, data...). "
            "Cada **linha** representa uma entidade do mundo real.")


def slide_07_tipos_dados():
    st.title("Tipos de dados")
    st.markdown("*(conteúdo em construção)*")

def slide_08_chave_primaria():
    st.title("Chave primária")
    st.markdown("*(conteúdo em construção)*")

def slide_09_chave_estrangeira():
    st.title("Chave estrangeira")
    st.markdown("*(conteúdo em construção)*")

def slide_10_exemplo_escola():
    st.title("Exemplo: schema de uma escola")
    st.markdown("*(conteúdo em construção)*")

# --- Slide 11: SELECT básico (query + resultado lado-a-lado) ---
def slide_11_select_basico():
    st.title("SELECT básico")
    st.markdown("A instrução `SELECT` recupera dados de uma ou mais tabelas.")

    esq, dir = st.columns(2)

    with esq:
        st.markdown("**Query:**")
        st.code("""
SELECT *
FROM alunos;
        """, language="sql")

    with dir:
        st.markdown("**Resultado:**")
        df = pd.DataFrame({
            "id":   [1, 2, 3],
            "nome": ["Ana", "Bruno", "Carla"],
            "idade": [21, 24, 19],
        })
        st.table(df)

    st.success("✅ O `*` significa **todas as colunas**. "
               "Em produção, prefira listar as colunas necessárias.")


def slide_12_select_colunas():
    st.title("SELECT com colunas específicas")
    st.markdown("*(conteúdo em construção)*")

# --- Slide 13: WHERE (query, resultado e caixa de atenção) ---
def slide_13_where():
    st.title("WHERE — filtros")
    st.markdown("A cláusula `WHERE` filtra as linhas retornadas.")

    st.code("""
SELECT nome, idade
FROM alunos
WHERE idade >= 21;
    """, language="sql")

    st.markdown("**Resultado:**")
    df = pd.DataFrame({
        "nome":  ["Ana", "Bruno"],
        "idade": [21, 24],
    })
    st.table(df)

    st.warning("⚠️  Sem `WHERE`, o `UPDATE` e o `DELETE` afetam **todas as linhas** da tabela!")


def slide_14_operadores():
    st.title("Operadores de comparação")
    st.markdown("*(conteúdo em construção)*")

def slide_15_like():
    st.title("LIKE e wildcards")
    st.markdown("*(conteúdo em construção)*")

def slide_16_order_by():
    st.title("ORDER BY")
    st.markdown("*(conteúdo em construção)*")

def slide_17_limit():
    st.title("LIMIT")
    st.markdown("*(conteúdo em construção)*")

def slide_18_agregacao():
    st.title("Funções de agregação")
    st.markdown("*(conteúdo em construção)*")

def slide_19_group_by():
    st.title("GROUP BY")
    st.markdown("*(conteúdo em construção)*")

def slide_20_having():
    st.title("HAVING")
    st.markdown("*(conteúdo em construção)*")

def slide_21_joins_conceito():
    st.title("JOINs — conceito")
    st.markdown("*(conteúdo em construção)*")

def slide_22_inner_join():
    st.title("INNER JOIN")
    st.markdown("*(conteúdo em construção)*")

def slide_23_left_join():
    st.title("LEFT JOIN")
    st.markdown("*(conteúdo em construção)*")

def slide_24_recursos():
    st.title("Recursos para aprender mais")
    st.markdown("*(conteúdo em construção)*")

def slide_25_perguntas():
    esq, meio, dir = st.columns([1, 2, 1])
    with meio:
        st.write("")
        st.write("")
        st.title("Perguntas?")
        st.subheader("Obrigado! 🎉")

# ============================================================
# Lista final na ordem de exibição.
# Para reordenar slides, basta mexer nesta lista.
# ============================================================
SLIDES = [
    slide_01_capa,
    slide_02_agenda,
    slide_03_o_que_e_sql,
    slide_04_para_que_serve,
    slide_05_bancos_relacionais,
    slide_06_anatomia_tabela,
    slide_07_tipos_dados,
    slide_08_chave_primaria,
    slide_09_chave_estrangeira,
    slide_10_exemplo_escola,
    slide_11_select_basico,
    slide_12_select_colunas,
    slide_13_where,
    slide_14_operadores,
    slide_15_like,
    slide_16_order_by,
    slide_17_limit,
    slide_18_agregacao,
    slide_19_group_by,
    slide_20_having,
    slide_21_joins_conceito,
    slide_22_inner_join,
    slide_23_left_join,
    slide_24_recursos,
    slide_25_perguntas,
]
