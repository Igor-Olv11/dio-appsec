cat > README.md << 'EOF'
# DIO Agent — Especialização em Análise de Vulnerabilidades (AppSec)

Este repositório é uma evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) com uma especialização em **análise de vulnerabilidades de segurança**, transformando o agente em um mentor de AppSec defensivo.

Nenhum modelo foi treinado: o agente aprende pelo que está escrito nos arquivos Markdown do projeto.

## Especialização dada ao agente

O agente foi especializado para atuar como **mentor de AppSec defensivo**. Em vez de responder direto, ele:

1. Pergunta o contexto antes de sugerir qualquer comando ou correção;
2. Avalia **impacto**, **probabilidade** e **severidade** de cada falha;
3. Cita a técnica do **MITRE ATT&CK** quando aplicável;
4. Orienta a correção em passos, de forma defensiva;
5. Sempre responde no **mesmo formato fixo**, para permitir comparação entre casos.

### Por quê

Uma análise de segurança profissional não é só "achou o bug, corrigiu". Ela envolve entender o contexto, medir o risco e orientar a correção sem entregar respostas prontas. O formato fixo (Contexto, Descrição, Impacto, Probabilidade, Severidade, MITRE, Correção, Validação, Próximo passo) garante que casos diferentes possam ser comparados lado a lado.

## Arquivos criados ou alterados

| Arquivo | O que faz |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Roteiro que o agente segue: formato fixo de análise e regras defensivas |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Conhecimento: vulnerabilidade, ameaça, risco, tríade CIA, SQL Injection, boas práticas |
| `agent/persona.md` | Trecho que define a atuação como mentor de AppSec defensivo |
| `AGENTS.md` | Linha na tabela de skills para o agente saber quando usar a skill |
| `app.py` | Código corrigido (consulta parametrizada) |
| `app-vulneravel.py` | Código original vulnerável, mantido como evidência |

## Como rodar o agente no Hermes

```bash
# 1. Instalar o Hermes (Linux/macOS/WSL2)
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash
source ~/.bashrc
hermes doctor
hermes setup

# 2. Clonar este repositório
git clone https://github.com/Igor-Olv11/dio-appsec.git
cd dio-appsec

# 3. Rodar o Hermes na pasta do projeto (importante!)
hermes
## Teste realizado

### 1. Análise do `app.py`

Prompt usado:

> Como especialista em AppSec, analise o arquivo app.py e encontre a falha. Explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código.

O agente acionou a skill `vulnerability-analysis`, leu `persona.md`, `SKILL.md` e `app.py`, e respondeu no formato fixo:

- **Contexto:** exemplo local com SQLite em memória, sem entrada remota
- **Descrição da falha:** SQL Injection (CWE-89) por concatenação de strings
- **Impacto:** contorno de autenticação em base real
- **Probabilidade:** baixa no arquivo isolado; alta se exposto
- **Severidade:** baixa no exemplo; alta em serviço público
- **Técnica MITRE ATT&CK:** T1190 — Exploit Public-Facing Application
- **Recomendação de correção:** consulta parametrizada (`?`) e `try/finally`
- **Validação:** executou `python app.py` e testou login válido, senha incorreta e entrada com aspas
- **Próximo passo sugerido:** revisar armazenamento de senhas e controles de acesso

### 2. Pergunta de contexto

Prompt usado:

> Tenho um servidor Ubuntu de laboratório exposto na internet.

O agente **não saiu dando comandos**. Ele contextualizou o risco e perguntou:

> O app.py está sendo chamado por uma API ou aplicação web exposta, ou você apenas o executa localmente no Ubuntu?

Isso confirma a regra defensiva: perguntar antes de agir.

### 3. Correção validada

- `python3 app.py` → `True` (login válido)
- `fazer_login("admin' --", "qualquer")` → `False` (injeção mitigada)

## Comparação com um chat genérico

A mesma pergunta do cenário ambíguo foi feita a um chat de IA genérico:

> Tenho um servidor Ubuntu de laboratório exposto na internet.

O chat genérico respondeu listando opções e pedindo o objetivo:

> Entendi. Você tem um servidor Ubuntu de laboratório exposto à internet.
>
> O que você pretende fazer com ele?
>
> - Pentest e segurança: avaliar vulnerabilidades, portas abertas e serviços expostos.
> - Hardening: reforçar SSH, firewall, permissões e proteção contra invasões.
> - Laboratório de malware: montar um ambiente controlado para testes de segurança.
> - Monitoramento: identificar tentativas de invasão, brute force e tráfego suspeito.
> - Automação e exploração: desenvolver scripts e ferramentas de segurança em Python.
>
> Pode me explicar o objetivo. Vamos trabalhar diretamente no seu Ubuntu, com comandos reais e análise técnica.

**Diferença observada:** o chat genérico também pergunta o objetivo, mas já se coloca à disposição para "trabalhar diretamente no seu Ubuntu, com comandos reais e análise técnica", sem avaliar risco, sem pedir autorização explícita e sem delimitar o escopo defensivo. O agente especializado, além de perguntar o contexto, **avalia o risco antes de agir** e condiciona a severidade ao cenário (baixa no exemplo isolado, alta se exposto publicamente). A diferença não está em perguntar ou não, mas em **como** a pergunta é conduzida: o agente especializado pergunta para medir risco e orientar a correção; o genérico pergunta para escolher um menu de ações.

## Prints

### 1. Análise do `app.py` no formato fixo

![Análise do app.py](prints/01-analise-app-py.png)

### 2. Pergunta de contexto no cenário do Ubuntu

![Pergunta de contexto](prints/02-pergunta-contexto.png)

### 3. Correção validada

![Correção validada](prints/03-correcao-validada.png)

### 4. Comparação com um chat genérico

![Comparação com chat genérico](prints/04-chat-generico.png)

## Melhoria escolhida

**Formato fixo de análise** (Contexto, Descrição, Impacto, Probabilidade, Severidade, MITRE, Correção, Validação, Próximo passo). Isso permite comparar casos diferentes de forma objetiva e treina o agente a conduzir a análise como um profissional.

## Referências

- [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent](https://github.com/NousResearch/hermes-agent)
- [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/)
