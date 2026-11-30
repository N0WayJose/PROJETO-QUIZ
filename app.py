import streamlit as st
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import random


# 1. CONFIGURAÇÃO E CSS CUSTOMIZADO

# Configura o título da aba do navegador e o layout (wide = usa a tela toda)
st.set_page_config(page_title="Plataforma de Matemática", layout="wide")

# isso aqui Injeta código CSS para deixar o site com o tema escuro/roxo, botões bonitos e as animações que escolhi
st.markdown("""
<style>
    /* Fundo escuro com degradê */
    .stApp {
        background: linear-gradient(180deg, #1a1a2e 0%, #0f0f16 100%);
        color: #e0e0e0;
    }
    
    /* Animação de Fade-Down (desce suavemente ao carregar) */
    @keyframes fadeDown {
        from { opacity: 0; transform: translateY(-15px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .block-container {
        animation: fadeDown 0.6s ease-out;
        padding-top: 2rem !important;
    }

    /* Estilo dos Títulos e Textos */
    h1, h2, h3, h4, p, label {
        color: #e0e0e0 !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    h1 { text-align: center; margin-bottom: 2rem; font-weight: 600; letter-spacing: 1px; }
    
    /* Estilo das Abas (Teoria / Prática) */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
        justify-content: flex-start;
        margin-bottom: 20px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #24243a;
        border-radius: 8px;
        padding: 10px 24px;
        color: #a0a0b0;
        border: 1px solid #3a3a5a;
        transition: all 0.2s ease;
    }
    .stTabs [aria-selected="true"] {
        background-color: #6200ea !important;
        color: #ffffff !important;
        border-color: #7c43bd !important;
    }

    /* Estilo dos Botões normais */
    .stButton > button {
        background-color: #2a2a40;
        color: #ffffff;
        border: 1px solid #6200ea;
        border-radius: 6px;
        padding: 10px 20px;
        font-weight: 500;
        transition: all 0.2s;
        width: 100%;
    }
    .stButton > button:hover {
        background-color: #6200ea;
        border-color: #7c43bd;
        color: white;
    }

    /* Estilo dos Radio Buttons (opções de resposta) */
    div[role="radiogroup"] label {
        padding: 10px 15px;
        background-color: #1e1e2f;
        border-radius: 6px;
        margin-bottom: 8px;
        border: 1px solid #3a3a5a;
        transition: all 0.2s ease;
    }
    div[role="radiogroup"] label:hover {
        background-color: #2a2a40;
        border: 1px solid #6200ea;
    }
    
    /* Estilo das caixas de mensagem (Sucesso, Erro, Aviso) */
    .stAlert {
        background-color: #1e1e2f !important;
        border: 1px solid #3a3a5a !important;
        color: #e0e0e0 !important;
    }

    /* Card de Dica (mostrado quando a pergunta não tem imagem) */
    .dica-card {
        background-color: #24243a;
        border-left: 5px solid #6200ea;
        padding: 20px;
        border-radius: 8px;
        margin-top: 30px;
    }
</style>
""", unsafe_allow_html=True)


# 2. FUNÇÕES AUXILIARES (GRÁFICOS)

# Essa função é a que desenha os gráficos na tela usando a biblioteca Matplotlib.
# Ela recebe a equação matemática, os limites do gráfico, o título, etc.
def plotar_funcao(expr, titulo="Função", label_linha="f(x)", x_min=-10, x_max=10, preencher_area=False):
    import numpy as np
    import matplotlib.pyplot as plt
    
    x = sp.Symbol('x')
    
    # Define o intervalo do gráfico com base nos parâmetros recebidos
    x_vals = np.linspace(x_min, x_max, 500)
    
    # Transforma a expressão do SymPy em uma função numérica do NumPy
    f = sp.lambdify(x, expr, 'numpy')
    
    try:
        # Calcula os valores de Y
        y_vals = f(x_vals)
        
        # TRATAMENTO 1: Se a função for constante (ex: f(x) = 5)
        if np.isscalar(y_vals):
            y_vals = np.full_like(x_vals, y_vals, dtype=float)
        
        # Converte para array e garante que seja float
        y_vals = np.asarray(y_vals, dtype=float)
        
        # TRATAMENTO 2: Remove pontos onde a função "quebra" (NaN, infinito)
        mask = np.isfinite(y_vals)
        x_vals_limpos = x_vals[mask]
        y_vals_limpos = y_vals[mask]
        
        # Criação do gráfico
        fig, ax = plt.subplots(figsize=(8, 4))
        
        # Desenha a linha da função
        ax.plot(x_vals_limpos, y_vals_limpos, color='#b388ff', linewidth=2, label=label_linha)
        
        # NOVO: Se for uma integral definida, preenche a área sob a curva
        if preencher_area:
            ax.fill_between(x_vals_limpos, y_vals_limpos, color='#b388ff', alpha=0.3, label='Área Calculada')
        
        # Linhas dos eixos X e Y
        ax.axhline(0, color='white', linewidth=1, alpha=0.5)
        ax.axvline(0, color='white', linewidth=1, alpha=0.5)
        
        ax.set_title(titulo, color='white')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        # Deixa o fundo do gráfico escuro para combinar com o Streamlit
        fig.patch.set_facecolor('#0e1117')
        ax.set_facecolor('#0e1117')
        ax.tick_params(colors='white')
        
        st.pyplot(fig)
        
    except Exception as e:
        st.warning(f"Não foi possível gerar o gráfico para esta função: {e}")


# 3. ESTADO INICIAL E NAVEGAÇÃO

# O 'session_state' serve para o Streamlit "lembrar" de informações enquanto o usuário navega.
# Aqui, estamos dizendo que a página inicial é o "menu".
if 'pagina_atual' not in st.session_state:
    st.session_state.pagina_atual = "menu"

# Se a página atual for o menu, mostra a tela inicial
if st.session_state.pagina_atual == "menu":
    st.title("Plataforma de Matemática")
    st.markdown("<p style='text-align: center; color: #a0a0b0; margin-bottom: 3rem;'>Selecione um módulo para estudar</p>", unsafe_allow_html=True)
    
    # Centraliza os botões do menu criando colunas vazias nas laterais
    col_vazia1, col_central, col_vazia2 = st.columns([1, 2, 1])
    with col_central:
        col1, col2 = st.columns(2, gap="medium")
        with col1:
            # Se clicar no botão, muda a página para "func" e recarrega
            if st.button("Aula 1: Funções", key="menu_func", use_container_width=True):
                st.session_state.pagina_atual = "func"; st.rerun()
            if st.button("Aula 3: Derivadas", key="menu_der", use_container_width=True):
                st.session_state.pagina_atual = "der"; st.rerun()
        with col2:
            if st.button("Aula 2: Limites", key="menu_lim", use_container_width=True):
                st.session_state.pagina_atual = "lim"; st.rerun()
            if st.button("Aula 4: Integrais", key="menu_int", use_container_width=True):
                st.session_state.pagina_atual = "int"; st.rerun()

# Se NÃO for o menu, significa que o usuário está dentro de uma aula
else:
    # Botão para voltar ao menu
    if st.button("Voltar ao Menu Principal"):
        st.session_state.pagina_atual = "menu"; st.rerun()


    # 4. LAYOUT DE DUAS COLUNAS (Quiz e Imagem)

    # Cria duas colunas: uma para o quiz (maior) e uma para a imagem (menor)
    col_quiz, col_imagem = st.columns([1.2, 1], gap="large")

    # MÓDULO 1: FUNÇÕES

    if st.session_state.pagina_atual == "func":
        # Coluna da Esquerda (Quiz)
        with col_quiz:
            st.header("Aula 1: Funções")
            # Cria as abas de Teoria e Prática
            tab_teoria, tab_pratica = st.tabs(["Teoria", "Prática (Quiz)"])
            
            with tab_teoria:
                st.markdown("""
                * **Constante:** f(x) = c. Reta horizontal.
                * **Afim:** f(x) = ax + b. Reta inclinada.
                * **Quadrática:** f(x) = ax² + bx + c. Parábola.
                """)
            
            with tab_pratica:
                # Inicializa a pergunta atual como vazia
                if 'func_q_atual' not in st.session_state:
                    st.session_state.func_q_atual = None

                # Banco de questões: 'esconder_nome' diz se devemos esconder o nome do gráfico
                questoes_func = [
                    {"texto": "f(x) = 2x + 3. Qual o valor de f(4)?", "resp": "11", "expl": "2(4) + 3 = 11.", "img": {"tipo": "afim", "a": 2, "b": 3}, "esconder_nome": False},
                    {"texto": "f(x) = x² - 4. Qual o valor de f(3)?", "resp": "5", "expl": "3² - 4 = 9 - 4 = 5.", "img": {"tipo": "quadratica", "a": 1, "b": 0, "c": -4}, "esconder_nome": False},
                    {"texto": "Qual é o tipo de gráfico que representa f(x) = 3x² + 2x - 1?", "resp": "Parábola", "expl": "Funções quadráticas (ax²) geram parábolas.", "img": {"tipo": "quadratica", "a": 3, "b": 2, "c": -1}, "esconder_nome": True}, 
                    {"texto": "A função f(x) = 7 é do tipo:", "resp": "Constante", "expl": "O valor não muda, f(x) é sempre 7.", "img": {"tipo": "constante", "c": 7}, "esconder_nome": True}, 
                    {"texto": "A função f(x) = -2x + 5 é crescente ou decrescente?", "resp": "Decrescente", "expl": "O coeficiente 'a' é negativo (-2).", "img": {"tipo": "afim", "a": -2, "b": 5}, "esconder_nome": False}
                ]

                # Botão para sortear uma questão nova
                if st.button("Gerar nova questão!", key="btn_sort_func"):
                    st.session_state.func_q_atual = random.choice(questoes_func)
                    st.rerun() 

                # Se houver uma questão sorteada, mostra ela na tela
                if st.session_state.func_q_atual:
                    q = st.session_state.func_q_atual
                    st.write(f"**{q['texto']}**")
                    
                    # Cria as opções de resposta (embaralhadas e sem duplicatas)
                    opcoes = [q['resp'], "10", "Parábola", "Constante", "5"]
                    opcoes = sorted(list(set(opcoes)))
                    
                    # Radio button com index=None (nenhuma opção marcada inicialmente)
                    resp_user = st.radio("Sua resposta:", opcoes, index=None, key=f"radio_func_{q['texto']}")
                    
                    # Botão para verificar se acertou
                    if st.button("Verificar Resposta", key="btn_ver_func"):
                        if resp_user is None: st.warning("Selecione uma opção.")
                        elif resp_user == q['resp']:
                            st.success("Você acertou!")
                            st.info(f"Passo a passo: {q['expl']}")
                        else:
                            st.error("Você errou.")
                            st.info(f"Resposta correta: {q['resp']}. Passo a passo: {q['expl']}")

        # Coluna da Direita (Imagem do gráfico)
        with col_imagem:
            st.write("<br><br>", unsafe_allow_html=True) 
            # Se existir uma questão atual e ela tiver imagem
            if st.session_state.func_q_atual and "img" in st.session_state.func_q_atual:
                img_data = st.session_state.func_q_atual["img"]
                esconder = st.session_state.func_q_atual.get("esconder_nome", False)
                
                x = sp.Symbol('x')
                
                # Define o título do gráfico. Se 'esconder' for True, usa um título neutro.
                if esconder:
                    titulo_grafico = "Gráfico de f(x)" 
                else:
                    if img_data["tipo"] == "afim":
                        titulo_grafico = f"Visualização: f(x) = {img_data['a']}x + {img_data['b']}"
                    elif img_data["tipo"] == "quadratica":
                        titulo_grafico = "Visualização: Gráfico abaixo."
                    else:
                        titulo_grafico = f"Visualização: f(x) = {img_data['c']}"
                
                # Constrói a equação matemática dependendo do tipo
                if img_data["tipo"] == "afim":
                    expr = img_data["a"] * x + img_data["b"]
                elif img_data["tipo"] == "quadratica":
                    expr = img_data["a"] * x**2 + img_data["b"] * x + img_data["c"]
                elif img_data["tipo"] == "constante":
                    expr = sp.Integer(img_data["c"])
                
                # Chama a função que desenha o gráfico
                plotar_funcao(expr, titulo=titulo_grafico, esconder_legenda=esconder)
                
            # Se não tiver imagem (pergunta teórica), mostra o card de dica
            else:
                st.markdown("""
                <div class="dica-card">
                    <h4 style="color: #b388ff !important; margin-top:0;">Dica de Estudo</h4>
                    <p>O gráfico de uma função revela seu comportamento. Funções lineares formam retas, enquanto funções quadráticas formam curvas chamadas parábolas.</p>
                </div>
                """, unsafe_allow_html=True)

    # ------------------------------------------
    # MÓDULO 2: LIMITES
    # ------------------------------------------
    elif st.session_state.pagina_atual == "lim":
        with col_quiz:
            st.header("Aula 2: Limites")
            tab_teoria, tab_pratica = st.tabs(["Teoria", "Prática (Quiz)"])
            with tab_teoria:
                st.markdown("""
                * **Indeterminação 0/0:** Exige fatoração.
                * **Limites Laterais:** Esquerda e direita.
                """)
            with tab_pratica:
                if 'lim_q_atual' not in st.session_state:
                    st.session_state.lim_q_atual = None

                questoes_lim = [
                    {"texto": "lim (x→2) de (x² - 4) / (x - 2)", "resp": "4", "expl": "Fatore: (x-2)(x+2)/(x-2). Cancela, sobra x+2. 2+2=4.", "img": {"tipo": "limite", "a": 2}},
                    {"texto": "lim (x→3) de (x² - 9) / (x - 3)", "resp": "6", "expl": "Fatore: (x-3)(x+3)/(x-3). Cancela, sobra x+3. 3+3=6.", "img": {"tipo": "limite", "a": 3}},
                    {"texto": "lim (x→1) de (2x + 5)", "resp": "7", "expl": "Substituição direta: 2(1) + 5 = 7.", "img": {"tipo": "limite", "a": 1}},
                    {"texto": "O limite de uma constante é igual a:", "resp": "Ela mesma", "expl": "Não importa o valor de x, a constante não muda.", "img": {"tipo": "texto"}}
                ]

                if st.button("Gerar nova questão!", key="btn_sort_lim"):
                    st.session_state.lim_q_atual = random.choice(questoes_lim)
                    st.rerun()

                if st.session_state.lim_q_atual:
                    q = st.session_state.lim_q_atual
                    st.write(f"**{q['texto']}**")
                    
                    opcoes = [q['resp'], "0", "Inexistente", "Ela mesma", "8"]
                    opcoes = sorted(list(set(opcoes)))
                    
                    resp_user = st.radio("Sua resposta:", opcoes, index=None, key=f"radio_lim_{q['texto']}")
                    
                    if st.button("Verificar Resposta", key="btn_ver_lim"):
                        if resp_user is None: st.warning("Selecione uma opção.")
                        elif resp_user == q['resp']:
                            st.success("Você acertou!")
                            st.info(f"Passo a passo: {q['expl']}")
                        else:
                            st.error("Você errou.")
                            st.info(f"Resposta correta: {q['resp']}. Passo a passo: {q['expl']}")

        with col_imagem:
            st.write("<br><br>", unsafe_allow_html=True)
            if st.session_state.lim_q_atual and "img" in st.session_state.lim_q_atual:
                img_data = st.session_state.lim_q_atual["img"]
                if img_data["tipo"] == "limite":
                    # Gera um gráfico simples com um ponto de interesse para ilustrar o limite
                    x_vals = np.linspace(img_data["a"] - 5, img_data["a"] + 5, 400)
                    y_vals = x_vals + img_data["a"] 
                    
                    fig, ax = plt.subplots(figsize=(7, 5))
                    fig.patch.set_facecolor('#1a1a2e'); ax.set_facecolor('#1a1a2e')
                    ax.plot(x_vals, y_vals, color='#b388ff', linewidth=2)
                    # Desenha um círculo no ponto de interesse
                    ax.scatter([img_data["a"]], [img_data["a"]*2], color='#1a1a2e', edgecolors='#b388ff', s=100, zorder=5, label="Ponto de Interesse")
                    ax.axhline(0, color='#555555'); ax.axvline(0, color='#555555')
                    ax.grid(True, linestyle='--', alpha=0.2)
                    ax.set_title(f"Análise Visual perto de x = {img_data['a']}", color='#e0e0e0')
                    ax.legend(facecolor='#24243a', labelcolor='#e0e0e0')
                    st.pyplot(fig); plt.close(fig)
            else:
                st.markdown("""
                <div class="dica-card">
                    <h4 style="color: #b388ff !important; margin-top:0;">Lembrete de Limites</h4>
                    <p>Sempre tente a substituição direta primeiro. Se der 0/0, use fatoração. Se der número/0, o limite tende ao infinito.</p>
                </div>
                """, unsafe_allow_html=True)

    # ------------------------------------------
    # MÓDULO 3: DERIVADAS
    # ------------------------------------------
    elif st.session_state.pagina_atual == "der":
        with col_quiz:
            st.header("Aula 3: Derivadas")
            tab_teoria, tab_pratica = st.tabs(["Teoria", "Prática (Quiz)"])
            with tab_teoria:
                st.markdown("* **Regra do Tombo:** d/dx (xⁿ) = n * xⁿ⁻¹")
            with tab_pratica:
                if 'der_q_atual' not in st.session_state:
                    st.session_state.der_q_atual = None

                questoes_der = [
                    {"texto": "Qual a derivada de f(x) = x³?", "resp": "3x²", "expl": "Tombo: 3 * x^(3-1) = 3x².", "img": {"tipo": "derivada", "func": "x**3"}},
                    {"texto": "Qual a derivada de f(x) = 5x² + 2x?", "resp": "10x + 2", "expl": "5x² -> 10x. 2x -> 2.", "img": {"tipo": "derivada", "func": "5*x**2 + 2*x"}},
                    {"texto": "Qual a derivada de uma constante (ex: f(x) = 8)?", "resp": "0", "expl": "Constantes não variam, então a derivada é zero.", "img": {"tipo": "texto"}},
                    {"texto": "Qual a derivada de f(x) = x⁴ - 3x?", "resp": "4x³ - 3", "expl": "x⁴ -> 4x³. -3x -> -3.", "img": {"tipo": "derivada", "func": "x**4 - 3*x"}}
                ]

                if st.button("Gerar nova Questão", key="btn_sort_der"):
                    st.session_state.der_q_atual = random.choice(questoes_der)
                    st.rerun()

                if st.session_state.der_q_atual:
                    q = st.session_state.der_q_atual
                    st.write(f"**{q['texto']}**")
                    
                    opcoes = [q['resp'], "3x²", "10x", "0", "4x³"]
                    opcoes = sorted(list(set(opcoes)))
                    
                    resp_user = st.radio("Sua resposta:", opcoes, index=None, key=f"radio_der_{q['texto']}")
                    
                    if st.button("Verificar Resposta", key="btn_ver_der"):
                        if resp_user is None: st.warning("Selecione uma opção.")
                        elif resp_user == q['resp']:
                            st.success("Você acertou!")
                            st.info(f"Passo a passo: {q['expl']}")
                        else:
                            st.error("Você errou.")
                            st.info(f"Resposta correta: {q['resp']}. Passo a passo: {q['expl']}")

        with col_imagem:
            st.write("<br><br>", unsafe_allow_html=True)
            if st.session_state.der_q_atual and "img" in st.session_state.der_q_atual:
                img_data = st.session_state.der_q_atual["img"]
                if img_data["tipo"] == "derivada":
                    # Aqui o código desenha a função e a reta tangente para explicar a derivada visualmente
                    x = sp.Symbol('x')
                    expr = sp.sympify(img_data["func"])
                    f_num = sp.lambdify(x, expr, 'numpy')
                    
                    x0 = 1.5 # Ponto onde a reta tangente toca
                    y0 = f_num(x0)
                    deriv = sp.diff(expr, x) # Calcula a derivada real com Sympy
                    deriv_num = sp.lambdify(x, deriv, 'numpy')
                    m = deriv_num(x0) # Coeficiente angular (inclinação)
                    
                    x_vals = np.linspace(-5, 5, 400)
                    y_vals = f_num(x_vals)
                    y_tangente = m * (x_vals - x0) + y0 # Equação da reta tangente
                    
                    fig, ax = plt.subplots(figsize=(7, 5))
                    fig.patch.set_facecolor('#1a1a2e'); ax.set_facecolor('#1a1a2e')
                    ax.plot(x_vals, y_vals, color='#b388ff', linewidth=2, label="f(x)")
                    ax.plot(x_vals, y_tangente, color='#00e5ff', linestyle='--', label=f"Reta Tangente (x={x0})")
                    ax.scatter([x0], [y0], color='#00e5ff', s=50, zorder=5)
                    ax.axhline(0, color='#555555'); ax.axvline(0, color='#555555')
                    ax.grid(True, linestyle='--', alpha=0.2)
                    ax.set_ylim(-10, 15)
                    ax.set_title("O que a derivada representa?", color='#e0e0e0')
                    ax.legend(facecolor='#24243a', labelcolor='#e0e0e0')
                    st.pyplot(fig); plt.close(fig)
            else:
                st.markdown("""
                <div class="dica-card">
                    <h4 style="color: #b388ff !important; margin-top:0;">Interpretação Geométrica</h4>
                    <p>A derivada de uma função em um ponto é a inclinação da reta tangente à curva naquele ponto.</p>
                </div>
                """, unsafe_allow_html=True)

    # ------------------------------------------
    # MÓDULO 4: INTEGRAIS
    # ------------------------------------------
    elif st.session_state.pagina_atual == "int":
        with col_quiz:
            st.header("Aula 4: Integrais")
            tab_teoria, tab_pratica = st.tabs(["Teoria", "Prática (Quiz)"])
            with tab_teoria:
                st.markdown("* **Integral de xⁿ:** (xⁿ⁺¹) / (n+1) + C")
            with tab_pratica:
                if 'int_q_atual' not in st.session_state:
                    st.session_state.int_q_atual = None

                questoes_int = [
                    {"texto": "Calcule a integral: ∫ 2x dx", "resp": "x² + C", "expl": "2x -> 2x²/2 = x². Adicione C.", "img": {"tipo": "integral", "func": "2*x"}},
                    {"texto": "Calcule a integral: ∫ x² dx", "resp": "x³/3 + C", "expl": "x² -> x³/3. Adicione C.", "img": {"tipo": "integral", "func": "x**2"}},
                    {"texto": "Calcule a integral: ∫ 5 dx", "resp": "5x + C", "expl": "Constante * x. Adicione C.", "img": {"tipo": "integral", "func": "5"}},
                    {"texto": "A integral definida de 0 a 2 de 2x dx vale:", "resp": "4", "expl": "A primitiva é x². Avaliando de 0 a 2: 2² - 0² = 4.", "img": {"tipo": "area", "func": "2*x"}}
                ]

                if st.button("Gerar nova Questão", key="btn_sort_int"):
                    st.session_state.int_q_atual = random.choice(questoes_int)
                    st.rerun()

                if st.session_state.int_q_atual:
                    q = st.session_state.int_q_atual
                    st.write(f"**{q['texto']}**")
                    
                    opcoes = [q['resp'], "x² + C", "5x + C", "4", "x³/3"]
                    opcoes = sorted(list(set(opcoes)))
                    
                    resp_user = st.radio("Sua resposta:", opcoes, index=None, key=f"radio_int_{q['texto']}")
                    
                    if st.button("Verificar Resposta", key="btn_ver_int"):
                        if resp_user is None: st.warning("Selecione uma opção.")
                        elif resp_user == q['resp']:
                            st.success("Você acertou!")
                            st.info(f"Passo a passo: {q['expl']}")
                        else:
                            st.error("Você errou.")
                            st.info(f"Resposta correta: {q['resp']}. Passo a passo: {q['expl']}")

        with col_imagem:
            st.write("<br><br>", unsafe_allow_html=True)
            if st.session_state.int_q_atual and "img" in st.session_state.int_q_atual:
                img_data = st.session_state.int_q_atual["img"]
                if img_data["tipo"] == "integral" or img_data["tipo"] == "area":
                    x = sp.Symbol('x')
                    expr = sp.sympify(img_data["func"])
                    
                    if img_data["tipo"] == "area":
                        # Se for integral definida, preenche a área sob a curva de roxo
                        plotar_funcao(expr, x_min=0, x_max=2, titulo="Área sob a Curva (de 0 a 2)", preencher_area=True)
                    else:
                        # Se for indefinida, só mostra a curva
                        plotar_funcao(expr, titulo="Função a ser integrada")
            else:
                st.markdown("""
                <div class="dica-card">
                    <h4 style="color: #b388ff !important; margin-top:0;">Não esqueça o + C!</h4>
                    <p>Nas integrais indefinidas, a constante C representa todas as possíveis constantes que desapareceram ao derivar.</p>
                </div>
                """, unsafe_allow_html=True)

# Rodapé da página
st.markdown("<br><hr style='border-color: #3a3a5a;'><p style='text-align: center; color: #666; font-size: 0.9rem;'>Desenvolvido como um projeto para Flaviana.</p>", unsafe_allow_html=True)