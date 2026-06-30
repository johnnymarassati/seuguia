# Implantação de Chatbot em VM na Oracle Cloud com LLM Open Source da Nvidia

## ▶️ ENTREGÁVEIS DO PROJETO

### Aplicação em Produção
O chatbot está acessível no endereço IP [147.15.62.217](http://147.15.62.217:8501), permitindo a interação via navegador web.

### Repositório Github
Repositório público, contendo:
- código fonte completo
- arquivo requirements
- arquivo gitignore
- readme com as instruções para implementação e uso

## ▶️ INTRODUÇÃO

### Objetivo
O objetivo deste projeto foi desenvolver e implantar um chatbot baseado em Inteligência Artificial Generativa, que contribua com roteiro de viagem para inreressados, entregando recomendações por exemplo de atrações, pontos turísticos e onde comer, considerando todo o contexto da viagem (data, viajantes, hobbies e etc.)

### Solução Desenvolvida
Código desenvolvido em Python, utilizando modelo open source disponibilizado pela NVIDIA. A aplicação foi desenvolvida em Python utilizando Streamlit e publicada em uma máquina virtual na Oracle Cloud.

## ▶️ INFRAESTRUTURA
- Virtual Machine na OCI  (Oracle Cloud Infrastructure)
- Sistema operacional Canonical Ubuntu 22.04 (Image: Canonical-Ubuntu-22.04-2026.02.28-0)
- Disco 47 GB
- Memória RAM 1GB (VM.Standard.E2.1.Micro)

## ▶️ MODELO LLM ESCOLHIDO

### Mistral AI
- Modelo: [mistral-large-3-675b-instruct-2512](https://build.nvidia.com/mistralai/mistral-large-3-675b-instruct-2512)
- Justificativa: Modelo free e denominado como ideal para uso em agentes de chat, oferencendo respostas mais adequadas quando comparadas à outros modelos utilizados, como por exemplo llama-3.3-70b-instruct.
- Principais características: Free endpoint, com 675 bilhões de parâmetros e multimodal.

## ▶️ DESENVOLVIMENTO

### Arquitetura da Aplicação:
1) A solução seguiu uma arquitetura cliente-servidor simplificada, onde o usuário acessa a interface web construída com Streamlit. Sempre que uma pergunta é enviada, o Streamlit encaminha a solicitação ao Python, responsável por controlar o fluxo de processamento.
2) A camada de aplicação recebe a mensagem do usuário, monta o prompt, realiza a autenticação utilizando a chave da API armazenada na variável de ambiente e envia a requisição ao modelo de linguagem disponibilizado pela NVIDIA.
3) O modelo processa o prompt e retorna uma resposta em formato textual. A aplicação interpreta essa resposta e a apresenta novamente ao usuário através da interface do Streamlit, mantendo o histórico da conversa durante a sessão.
4) Essa arquitetura separa a interface lógica da camada de inferência do modelo, facilitando por exemplo, substituição do modelo de IA, inclusão de memória conversacional ou integração com RAG e MCP.

```mermaid
flowchart TD

    U["👤 Usuário"]

    S["🖥️ Interface Streamlit
    • Caixa de texto
    • Histórico da conversa"]

    P["🐍 Aplicação Python
    • Controle do fluxo
    • Prompt Engineering
    • Tratamento de erros
    • Gerenciamento de sessão"]

    N["🤖 NVIDIA API / NIM
    Modelo Open Source"]

    R["💬 Resposta em Linguagem Natural"]

    U --> S
    S --> P
    P -->|"HTTPS + API Key"| N
    N --> R
    R --> S
```

### Bibliotecas Utilizadas
- os
- streamlit
- dotenv
- chatlas
- openai

## ▶️ Implantação

### Publicação na Oracle Cloud
Após a conclusão do desenvolvimento e dos testes locais, a aplicação foi implantada em uma máquina virtual (VM) da Oracle Cloud Infrastructure (OCI), permitindo o acesso público por meio de um endereço IP. O processo de implantação seguiu as seguintes etapas:

1) Provisionamento da máquina virtual
   - Criação de uma instância gratuita (Always Free) na Oracle Cloud.
   - Configuração do sistema operacional Linux.
   - Liberação das portas necessárias no Security List da VCN (porta 8501 para o Streamlit)
2) Acesso remoto
   - Conexão à máquina virtual utilizando o protocolo SSH com autenticação por chave pública.
   - Configuração do ambiente Python e instalação das dependências do projeto utilizando o arquivo `requirements.txt`.
3) Transferência da aplicação
   - Sincronização dos arquivos do projeto entre o computador local e a máquina virtual utilizando o comando `rsync`, permitindo enviar apenas os arquivos alterados de forma eficiente.
4) Configuração do ambiente
   - Criação do arquivo `.env` contendo a chave da API da NVIDIA.
   - Instalação das bibliotecas necessárias e criação do ambiente virtual para isolar as dependências da aplicação.
5) Execução da aplicação
   - Inicialização do Streamlit configurado para aceitar conexões externas (`0.0.0.0`).
6) Disponibilização
   - A aplicação passou a responder pelo endereço IP público da máquina virtual, tornando o chatbot acessível diretamente pelo navegador.


### Desafio Encontrado
Ao desconectar da VM, a solução também saia do ar. Então a solução foi executar uma sessão persistente utilizando serviço systemd, que inicia o Streamlit automaticamente quando a VM reinicia e continua rodando mesmo quando há a desconexão ssh.


## ▶️ Discussão

### Lições aprendidas
Planejamento da arquitetura OCI, conexão SSH, sincronismo de arquivos Rsync, entre outras.

### Possíveis Melhorias
Na aplicação, utilização de chamadas de prompts condicionadas à variáveis e contexto do usuário na sessão e utilização de botões de ações disponíveis no Streamlit.


Autor: Johnny Marassati







