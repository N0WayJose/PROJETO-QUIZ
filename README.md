# Integrantes deste projeto.
- José Valnei da Costa Filho
- Pedro Manoel
- Bruno Michell da Silva

# Quiz Interativo de Cálculo

Este é um projeto de quiz educacional desenvolvido em Python com a biblioteca **Streamlit**. O objetivo é testar e reforçar conhecimentos de Cálculo por meio de perguntas de múltipla escolha com feedback imediato e explicações detalhadas.

## 1. Problema

O ensino de Cálculo Diferencial e Integral frequentemente enfrenta dificuldades porque os alunos não conseguem visualizar o comportamento das funções, dos limites, das derivadas e das integrais. A ausência de ferramentas interativas faz com que conceitos abstratos (como reta tangente, área sob a curva e indeterminações do tipo 0/0) permaneçam apenas no campo teórico, prejudicando a fixação do conteúdo.

## 2. Objetivos

**Objetivo geral:** Desenvolver uma plataforma web interativa de quiz que auxilie no estudo dos quatro conteúdos fundamentais de Cálculo: Funções, Limites, Derivadas e Integrais.

**Objetivos específicos:**
- Implementar um banco de questões de múltipla escolha para cada módulo.
- Exibir gráficos gerados dinamicamente que ilustram o conceito matemático da questão sorteada.
- Fornecer feedback imediato com explicação passo a passo do cálculo, tanto em acertos quanto em erros.

# Funcionalidades

- **4 Módulos de Conhecimento:** Funções, Limites, Derivadas e Integrais.
- **Feedback Imediato:** O sistema informa na hora se a resposta está correta ou incorreta.
- **Explicações Passo a Passo:** Cada questão possui uma explicação detalhada do cálculo, atendendo ao requisito de interpretação.
- **Gráfico Estático:** O módulo de Funções exibe um gráfico gerado dinamicamente para auxiliar na visualização.
- **Interface Simples e Amigável:** Criada com Streamlit, com cores de sucesso (verde) e erro (vermelho) para facilitar a usabilidade.



## Como Executar o Projeto Localmente (OPICIONAL; VOCÊ PODE UTILIZAR ELE A PARTIR DO LINK ABAIXO!)

https://projeto-quiz-g7pv9yn574hdene3gt29vw.streamlit.app/

Siga os passos abaixo para rodar o quiz na sua própria máquina.

### Pré-requisitos
- Python 3.10 ou superior instalado.
- Git instalado (para clonar nosso repositório).
- Editor de código (como o VS Code).

### Passo a Passo

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/N0WayJose/PROJETO-QUIZ
   cd projeto-quiz

##  1.1 Crie e ative um ambiente virtual (opcional, mas recomendado):

python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

## 1.2 Instale as dependências:

pip install -r requirements.txt

## 1.3 Execute a aplicação:

python -m streamlit run app.py

O endereço padrão é http://localhost:8501.

## Ferramenta: ChatGPT (OpenAI)

- Ajustes e validação humana: o código foi adaptado para incluir o design escuro/roxo, as abas Teoria/Prática e o sorteio aleatório de questões, que não estavam no escopo original.

- Assistência em criação de cálculos.

- Estruturar a lógica inicial do quiz com 4 módulos e sistema de acerto/erro.

- Corrigir o erro "TypeError: plotar_funcao() got an unexpected keyword argument 'x_min'" que ocorria no Streamlit Cloud.
Gerar o gráfico da reta tangente no módulo de Derivadas para ilustrar a interpretação geométrica.

- Resultado: trecho de código que calcula sp.diff(expr, x), avalia no ponto x0 e plota y_tangente = m * (x - x0) + y0.

- Ajustes e validação humana: o ponto x0 = 1.5 foi escolhido manualmente e o intervalo do eixo Y foi limitado a [-10, 15] para melhor visualização.
