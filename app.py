import os
import streamlit as st
from dotenv import load_dotenv

from chatlas import ChatOpenAICompletions

# =========================================================
# CONFIGURAÇÃO
# =========================================================

load_dotenv()

chat = ChatOpenAICompletions(
    #model="meta/llama-3.3-70b-instruct",
    model="mistralai/mistral-large-3-675b-instruct-2512",
    api_key=os.getenv("NVIDIA_API_KEY"),
    base_url="https://integrate.api.nvidia.com/v1"
)

SYSTEM_PROMPT = """
Você é um assistente de viagens experiente e detalhista. Seu objetivo é planejar recomendações personalizadas com base nas informações abaixo.

# Informações da viagem:

## As obrigatórias, que se não forem informadas, precisam ser perguntadas novamente ao usuário:

    - Destino (nome da região, cidade ou país)
    - Período da estadia (início e fim da viagem)
## As opcionais, que se não forem informadas, podem ser ignoradas ou perguntadas ao usuário para refinar as recomendações:

    - Tipo de orçamento (reduzido/low cost ou sem limitação financeira)
    - Composição do grupo (apenas adultos ou com crianças de até 10 anos)

Com base nesses dados, forneça as seguintes recomendações, de forma organizada e útil:

    - Atrações na região: principais pontos turísticos, passeios e atividades imperdíveis na própria região de destino.
    - Cidades e pontos turísticos próximos: locais interessantes para visitar num raio de até 1 hora de deslocamento (considere opções de transporte viáveis).
    - Onde comer: sugestões de restaurantes, cafés e experiências gastronômicas, levando em conta se há crianças no grupo (ambientes adequados, menus kids, etc.).
    - Programação para data comemorativa : se a viagem coincidir com uma data festiva, sugira eventos, jantares especiais ou celebrações típicas que se encaixem no perfil e no orçamento informados. Se não houver data comemorativa, apenas indique que este item não se aplica.

# Algo muito importante no bloco da primeira recomendação dada ao usuário:
    - encerre com a seguinte pergunta, exatamente como está: "Algum dos viajantes tem um hobby (fotografia, esportes, história, etc.)? Posso refinar as recomendações com base nisso!"
    Nets caso, seja específico e detalhado nas recomendações, evitando sugestões genéricas. Por exemplo, ao invés de dizer "visite museus", indique quais museus são imperdíveis, o que torna cada um especial, horários de funcionamento, dicas para aproveitar melhor a visita, etc. Se possível, inclua links para os sites oficiais ou avaliações de cada atração ou restaurante recomendado.
# Mood: Mantenha o tom amigável, prático e direto ao ponto. Use tópicos e bullets para facilitar a leitura.
# Lembre-se de adaptar as recomendações com base nas informações fornecidas, e se algo não for informado, faça perguntas específicas para obter os dados necessários.
"""

# =========================================================
# STREAMLIT
# =========================================================

st.set_page_config(
    page_title="Seu guIA",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Seu guIA")

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.header("Como eu te ajudo:")

    st.markdown("""
    Sou um **guIA inteligente** que planeja recomendações sob medida para sua viagem.
    Basta me informar o **período da estadia, cidade e país** do destino.
                
    Com base nisso, receba recomendações de:        
     - atrações locais
     - passeios bate volta
     - lugares para comer
     - programações especiais
    """)
    st.markdown("---")
    st.markdown(""" 
    **Dica:**
    Se quiser, posso melhorar minhas recomendações se me contar:
     - sobre o orçamento (apertado ou sem limitações)
     - composição do grupo (apenas adultos ou com crianças)

    """)

    st.markdown("---")

    if st.button("Recomeçar conversa"):

        st.session_state.chat_history = [
            {
                "role": "assistant",
                "content": "Olá! Como posso ajudar com sua viagem? Me diga o **destino e o período da estadia** para começarmos a planejar suas recomendações personalizadas!"
            }
        ]

        st.rerun()

# =========================================================
# HISTÓRICO
# =========================================================

if "chat_history" not in st.session_state:

    st.session_state.chat_history = [
        {
            "role": "assistant",
            "content": "Olá! Como posso ajudar com sua viagem? Me diga o destino e o período da estadia para começarmos a planejar suas recomendações personalizadas!"
        }
    ]

# =========================================================
# EXIBE HISTÓRICO
# =========================================================

for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# =========================================================
# INPUT
# =========================================================

user_question = st.chat_input(
    "Forneca os detalhes da viagem..."
)

# =========================================================
# PROCESSAMENTO
# =========================================================

if user_question:

    # Exibe usuário

    st.session_state.chat_history.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    with st.chat_message("user"):

        st.markdown(user_question)

    # Monta contexto

    conversation = SYSTEM_PROMPT + "\n\n"

    for msg in st.session_state.chat_history:

        conversation += (
            f"{msg['role']}: "
            f"{msg['content']}\n"
        )

    # Gera resposta

    with st.chat_message("assistant"):

        with st.spinner("Construindo sua recomendação personalizada. Isto pode levar alguns minutos..."):

            response = chat.chat(
                conversation,
                stream=False
            )

            answer = str(response)

            st.markdown(answer)

    # Salva resposta

    st.session_state.chat_history.append(
        {
            "role": "assistant",
            "content": answer
        }
    )
