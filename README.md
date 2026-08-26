# Bot de Atendimento - Ordens de Servico

Chatbot de atendimento via Telegram, em Python. Responde perguntas frequentes automaticamente e consulta em tempo real o status das ordens de servico de um cliente, integrando com o backend do projeto [gestao-ordens-servico](https://github.com/JoseNeto-G/gestao-ordens-servico).

E o terceiro projeto do ecossistema: um painel web para a equipe, um app mobile para os tecnicos de campo, e este bot para o autoatendimento dos clientes.

## Stack

- Python
- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) para a integracao com a API do Telegram
- requests para consumir a API do backend
- python-dotenv para configuracao via `.env`

## Funcionalidades

- `/start` e `/help` com instrucoes de uso
- `/status <nome ou telefone>` - busca o cliente pelo nome ou telefone e retorna as ordens de servico e o status de cada uma
- Respostas automaticas para perguntas frequentes (horario de atendimento, orcamento, como abrir uma ordem de servico) - a base de perguntas fica em `src/faq.py` e pode ser adaptada para qualquer negocio
- O bot usa uma conta de servico para consultar a API - quem conversa no Telegram nunca tem acesso a nenhuma credencial

## Como rodar

Este bot depende do backend do projeto [gestao-ordens-servico](https://github.com/JoseNeto-G/gestao-ordens-servico) rodando.

```bash
# 1) suba o backend (no repo gestao-ordens-servico)
cd backend
npm install
cp .env.example .env
npm run seed
npm run dev

# 2) neste projeto, crie um ambiente virtual e instale as dependencias
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3) copie o .env de exemplo e configure
cp .env.example .env
```

No `.env`, configure:

- `BOT_TOKEN`: crie um bot conversando com o [@BotFather](https://t.me/BotFather) no Telegram e cole o token gerado
- `API_BASE_URL`: endereco do backend (padrao `http://localhost:3333/api`)
- `API_EMAIL` / `API_PASSWORD`: credenciais da conta de servico usada pelo bot (por padrao, o usuario admin criado pelo seed)

Depois, rode:

```bash
python main.py
```

Fale com o seu bot no Telegram e teste com `/status Oficina Silva` (um dos clientes de exemplo do seed).

## Estrutura

```
main.py                # ponto de entrada
src/
  bot.py                # handlers do Telegram (start, help, status, texto livre)
  api_client.py         # integracao com a API do gestao-ordens-servico
  faq.py                # base de perguntas e respostas automaticas
  config.py             # leitura das variaveis de ambiente
```

---

Desenvolvido por [Jose Neto](https://github.com/JoseNeto-G).
