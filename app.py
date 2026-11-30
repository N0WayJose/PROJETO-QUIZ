import streamlit as st
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(page_title="Quiz de Cálculo", layout="wide")

# --- CSS CUSTOMIZADO (FONTES E ESTILO) ---
st.markdown("""
<style>
    /* Importando fontes do Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

    /* Fonte principal para todo o app */
    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    /* Título principal com degradê */
    h1 {
        font-family: 'Poppins', sans-serif;
        font-weight: 700;
        background: linear-gradient(90deg, #00d4ff, #b388ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -1px;
    }

    /* Subtítulos */
    h2, h3 {
        font-family: 'Poppins', sans-serif;
        font-weight: 600;
        color: #e0e0e0;
    }

    /* Blocos de fórmulas matemáticas */
    .katex, .katex-display {
        font-family: 'JetBrains Mono', monospace !important;
    }

    /* Ajuste nos botões */
    .stButton > button {
        font-family: 'Poppins', sans-serif;
        font-weight: 600;
        border-radius: 8px;
        background: linear-gradient(90deg, #00d4ff, #b388ff);
        color: #0e1117;
        border: none;
        transition: 0.3s;
    }
    .stButton > button:hover {
        opacity: 0.85;
        transform: translateY(-1px);
    }

    /* Caixas de sucesso, erro e info */
    .stAlert {
        font-family: 'Poppins', sans-serif;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

st.title("Quiz Interativo de Cálculo")

# --- FUNÇÃO DE PLOTAR GRÁFICOS ---
def plotar_funcao(expr, titulo="Função", label_linha="f(x)", x_min=-10, x_max=10, preencher_area=False, a=0, b=0):
    x = sp.Symbol('x')
    x_vals = np.linspace(x_min, x_max, 500)
    f = sp.lambdify(x, expr, 'numpy')
    
    try:
        y_vals = f(x_vals)
        
        if np.isscalar(y_vals):
            y_vals = np.full_like(x_vals, y_vals, dtype=float)
        
        y_vals = np.asarray(y_vals, dtype=float)
        
        mask = np.isfinite(y_vals)
        x_vals_limpos = x_vals[mask]
        y_vals_limpos = y_vals[mask]

        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(x_vals_limpos, y_vals_limpos, color='#00d4ff', linewidth=2, label=label_linha)

        if preencher_area:
            x_area = np.linspace(a, b, 200)
            y_area = f(x_area)
            ax.fill_between(x_area, y_area, color='#00d4ff', alpha=0.3, label=f'Área de {a} a {b}')

        ax.axhline(0, color='gray', linewidth=1)
        ax.axvline(0, color='gray', linewidth=1)
        ax.set_title(titulo, color='white', fontfamily='Poppins', fontweight='bold')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        fig.patch.set_facecolor('#0e1117')
        ax.set_facecolor('#0e1117')
        ax.tick_params(colors='white')
        ax.xaxis.label.set_color('white')
        ax.yaxis.label.set_color('white')
        
        st.pyplot(fig)
    except Exception as e:
        st.error(f"Não foi possível gerar o gráfico: {e}")


# --- MENU LATERAL ---
st.sidebar.header("Navegação")
modulo = st.sidebar.selectbox(
    "Escolha o Módulo:",
    ["Aula 1 - Funções", "Aula 2 - Limites", "Aula 3 - Derivadas", "Aula 4 - Integrais"]
)

st.sidebar.markdown("---")
st.sidebar.info("Este app é um Quiz interativo. Responda às perguntas e receba a explicação passo a passo.")

# ==========================================
# MÓDULO 1: FUNÇÕES
# ==========================================
if modulo == "Aula 1 - Funções":
    st.header("Módulo 1: Funções")
    
    tab1, tab2 = st.tabs(["Quiz", "Calculadora / Visualizador"])
    
    with tab1:
        st.subheader("Questão 1: Qual o valor de f(2) para f(x) = 3x + 1?")
        resp1 = st.radio("Selecione:", ["A) 5", "B) 6", "C) 7", "D) 8"], key="m1q1")
        if st.button("Verificar Questão 1", key="btn1"):
            if resp1 == "C) 7":
                st.success("Você acertou!")
            else:
                st.error("Você errou. A resposta correta é C) 7.")
            st.info("Explicação:\nSubstituindo x por 2: f(2) = 3*(2) + 1 = 6 + 1 = 7.")
            plotar_funcao(3*sp.Symbol('x') + 1, titulo="f(x) = 3x + 1", x_min=-5, x_max=5)
            
        st.markdown("---")
        
        st.subheader("Questão 2: A função f(x) = x² é classificada como:")
        resp2 = st.radio("Selecione:", ["A) Afim", "B) Quadrática", "C) Exponencial", "D) Logarítmica"], key="m1q2")
        if st.button("Verificar Questão 2", key="btn2"):
            if resp2 == "B) Quadrática":
                st.success("Você acertou!")
            else:
                st.error("Você errou. A resposta correta é B) Quadrática.")
            st.info("Explicação:\nO termo 'x²' indica uma função de 2º grau (quadrática), cujo gráfico é uma parábola.")
            plotar_funcao(sp.Symbol('x')**2, titulo="f(x) = x²", x_min=-5, x_max=5)

    with tab2:
        st.subheader("Visualizador de Funções")
        st.write("Escolha uma função para ver o gráfico, domínio, imagem e tabela de valores.")
        
        funcao_selecionada = st.selectbox(
            "Escolha a função:",
            ["Constante: f(x) = 4", "Afim: f(x) = 2x + 1", "Linear: f(x) = -3x", 
             "Quadrática: f(x) = x² - 4", "Modular: f(x) = |x|", 
             "Exponencial: f(x) = 2^x", "Logarítmica: f(x) = log(x)", "Trigonométrica: f(x) = sen(x)"]
        )
        
        x = sp.Symbol('x')
        if "Constante" in funcao_selecionada:
            expr = 4; dom = "Todos os Reais"; img = "y = 4"
        elif "Afim" in funcao_selecionada:
            expr = 2*x + 1; dom = "Todos os Reais"; img = "Todos os Reais"
        elif "Linear" in funcao_selecionada:
            expr = -3*x; dom = "Todos os Reais"; img = "Todos os Reais"
        elif "Quadrática" in funcao_selecionada:
            expr = x**2 - 4; dom = "Todos os Reais"; img = "y >= -4"
        elif "Modular" in funcao_selecionada:
            expr = sp.Abs(x); dom = "Todos os Reais"; img = "y >= 0"
        elif "Exponencial" in funcao_selecionada:
            expr = 2**x; dom = "Todos os Reais"; img = "y > 0"
        elif "Logarítmica" in funcao_selecionada:
            expr = sp.log(x); dom = "x > 0"; img = "Todos os Reais"
        elif "Trigonométrica" in funcao_selecionada:
            expr = sp.sin(x); dom = "Todos os Reais"; img = "-1 <= y <= 1"
            
        col1, col2 = st.columns(2)
        col1.metric("Domínio", dom)
        col2.metric("Imagem", img)
        
        plotar_funcao(expr, titulo=funcao_selecionada)
        
        st.write("Tabela de Entradas e Saídas (Amostra):")
        x_vals = [-2, -1, 0, 1, 2]
        y_vals = [float(expr.subs(x, val).evalf()) if expr.is_real else expr.subs(x, val) for val in x_vals]
        df = pd.DataFrame({"x (Entrada)": x_vals, "f(x) (Saída)": y_vals})
        st.dataframe(df)

# ==========================================
# MÓDULO 2: LIMITES
# ==========================================
elif modulo == "Aula 2 - Limites":
    st.header("Módulo 2: Limites")
    tab1, tab2 = st.tabs(["Quiz", "Calculadora de Limites"])
    
    with tab1:
        st.subheader("Questão 1: Qual o valor de lim(x->2) (x²)?")
        resp1 = st.radio("Selecione:", ["A) 2", "B) 4", "C) 8", "D) 0"], key="m2q1")
        if st.button("Verificar Questão 1"):
            if resp1 == "B) 4":
                st.success("Você acertou!")
            else:
                st.error("Você errou. A resposta correta é B) 4.")
            st.info("Explicação:\nComo a função é contínua, basta substituir o valor de x: (2)² = 4.")

        st.markdown("---")
        st.subheader("Questão 2: O que acontece com lim(x->0) 1/x²?")
        resp2 = st.radio("Selecione:", ["A) É 0", "B) É 1", "C) Tende ao infinito (+infinito)", "D) Não existe"], key="m2q2")
        if st.button("Verificar Questão 2"):
            if resp2 == "C) Tende ao infinito (+infinito)":
                st.success("Você acertou!")
            else:
                st.error("Você errou. A resposta correta é C) Tende ao infinito (+infinito).")
            st.info("Explicação:\nQuando x se aproxima de 0, x² se torna um número minúsculo. Dividir 1 por um número quase zero gera um número gigantesco (infinito).")

    with tab2:
        st.subheader("Calculadora de Limites Livre")
        x = sp.Symbol('x')
        func_lim = st.text_input("Digite a função (ex: (x**2 - 4)/(x - 2) ou sin(x)/x):", "sin(x)/x")
        ponto = st.number_input("Tender a x =", value=0.0)
        
        if st.button("Calcular Limite"):
            try:
                expr = sp.sympify(func_lim)
                resultado = sp.limit(expr, x, ponto)
                st.latex(rf"\lim_{{x \to {ponto}}} {sp.latex(expr)} = {sp.latex(resultado)}")
                st.success("Cálculo realizado com sucesso!")
            except Exception as e:
                st.error(f"Erro ao calcular: {e}")

# ==========================================
# MÓDULO 3: DERIVADAS
# ==========================================
elif modulo == "Aula 3 - Derivadas":
    st.header("Módulo 3: Derivadas")
    tab1, tab2 = st.tabs(["Quiz", "Calculadora de Derivadas"])
    
    with tab1:
        st.subheader("Questão 1: Qual a derivada da função f(x) = x³?")
        resp1 = st.radio("Selecione:", ["A) x²", "B) 3x²", "C) 3x", "D) x^4/4"], key="m3q1")
        if st.button("Verificar Questão 1"):
            if resp1 == "B) 3x²":
                st.success("Você acertou!")
            else:
                st.error("Você errou. A resposta correta é B) 3x².")
            st.info("Explicação:\nRegra da potência: f'(x) = n * x^(n-1). Logo, 3 * x^(3-1) = 3x².")
            
        st.markdown("---")
        st.subheader("Questão 2: Qual a derivada de uma constante f(x) = 7?")
        resp2 = st.radio("Selecione:", ["A) 7", "B) 1", "C) 0", "D) 7x"], key="m3q2")
        if st.button("Verificar Questão 2"):
            if resp2 == "C) 0":
                st.success("Você acertou!")
            else:
                st.error("Você errou. A resposta correta é C) 0.")
            st.info("Explicação:\nA derivada de qualquer constante é sempre zero, pois não há variação.")

    with tab2:
        st.subheader("Calculadora de Derivadas Livre")
        x = sp.Symbol('x')
        func_der = st.text_input("Digite a função (ex: x**3 + 2*x):", "x**3 + 2*x")
        
        if st.button("Calcular Derivada"):
            try:
                expr = sp.sympify(func_der)
                derivada = sp.diff(expr, x)
                st.write("Função original:")
                st.latex(sp.latex(expr))
                st.write("Derivada:")
                st.latex(sp.latex(derivada))
                st.success("Derivada calculada com sucesso!")
            except Exception as e:
                st.error(f"Erro ao calcular: {e}")

# ==========================================
# MÓDULO 4: INTEGRAIS
# ==========================================
elif modulo == "Aula 4 - Integrais":
    st.header("Módulo 4: Integrais")
    tab1, tab2 = st.tabs(["Quiz", "Calculadora de Integrais"])
    
    with tab1:
        st.subheader("Questão 1: Qual o resultado da integral indefinida de 2x dx?")
        resp1 = st.radio("Selecione:", ["A) x²", "B) x² + C", "C) 2x² + C", "D) 2 + C"], key="m4q1")
        if st.button("Verificar Questão 1"):
            if resp1 == "B) x² + C":
                st.success("Você acertou!")
            else:
                st.error("Você errou. A resposta correta é B) x² + C.")
            st.info("Explicação:\nA integral de x é x²/2. Multiplicando pela constante 2, temos 2 * (x²/2) = x². Não esqueça da constante C!")
            
        st.markdown("---")
        st.subheader("Questão 2: Qual a integral definida de 0 a 2 de x dx?")
        resp2 = st.radio("Selecione:", ["A) 1", "B) 2", "C) 4", "D) 0"], key="m4q2")
        if st.button("Verificar Questão 2"):
            if resp2 == "B) 2":
                st.success("Você acertou!")
            else:
                st.error("Você errou. A resposta correta é B) 2.")
            st.info("Explicação:\nA primitiva é x²/2. Avaliando de 0 a 2: (2²/2) - (0²/2) = 2 - 0 = 2.")
            plotar_funcao(sp.Symbol('x'), titulo="Área da Integral de x (0 a 2)", x_min=-1, x_max=3, preencher_area=True, a=0, b=2)

    with tab2:
        st.subheader("Calculadora de Integrais Livre")
        x = sp.Symbol('x')
        func_int = st.text_input("Digite a função (ex: x**2 + 3):", "x**2")
        
        tipo_integral = st.radio("Tipo:", ["Indefinida", "Definida"])
        
        if tipo_integral == "Definida":
            col1, col2 = st.columns(2)
            a = col1.number_input("Limite Inferior (a):", value=0.0)
            b = col2.number_input("Limite Superior (b):", value=2.0)
            
        if st.button("Calcular Integral"):
            try:
                expr = sp.sympify(func_int)
                if tipo_integral == "Indefinida":
                    resultado = sp.integrate(expr, x)
                    st.latex(rf"\int {sp.latex(expr)} \,dx = {sp.latex(resultado)} + C")
                    st.success("Integral indefinida calculada!")
                    plotar_funcao(expr, titulo="Função a ser integrada")
                else:
                    resultado = sp.integrate(expr, (x, a, b))
                    st.latex(rf"\int_{{{a}}}^{{{b}}} {sp.latex(expr)} \,dx = {sp.latex(resultado)}")
                    st.success("Integral definida calculada!")
                    plotar_funcao(expr, titulo=f"Área sob a Curva (de {a} a {b})", x_min=a-2, x_max=b+2, preencher_area=True, a=a, b=b)
            except Exception as e:
                st.error(f"Erro ao calcular: {e}")