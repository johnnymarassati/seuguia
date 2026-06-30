CHATBOT COM LLM OPENSOURCE DA NVIDIA

1) Instalação

    a) Clone o projeto > git clone https://github.com/johnnymarassati/seuguia.git
    b) Entre na pasta do projeto, utilizando comando cd
    c) Crie ambiente virtual > python -m venv .venv
    d) Ative o ambiente virtual > source .venv/bin/activate
    e) Instale as bibliotecas > pip install -r requirements.txt

2) Configuração

    a) Criar arquivo .env na pasta projeto
    b) Assim como no exemplo .env.example, preencher o arquivo .env com a chave da NVIDIA > OPENAI_API_KEY=xxxxxxxx

3) Execução

    a) No terminal, dar comando > streamlit run app.py


Autor: Johnny Marassati