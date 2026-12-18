# DIO Agent — Especialização em Análise de Vulnerabilidades (AppSec)

**Transformando um agente de IA em um mentor de segurança defensiva, com análise contextual de vulnerabilidades, avaliação de riscos e orientação estruturada para correção.**

Este projeto consiste na evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent), incorporando uma especialização em **Application Security (AppSec)** por meio de arquivos de conhecimento, instruções de comportamento e uma skill dedicada à análise de vulnerabilidades.

O objetivo é fazer com que o agente deixe de atuar apenas como um assistente genérico de programação e passe a conduzir análises de segurança de maneira mais criteriosa, contextualizada e orientada à defesa.

> **Importante:** Nenhum modelo de IA foi treinado ou ajustado. A especialização foi implementada por meio de arquivos Markdown que orientam o comportamento, o conhecimento e o fluxo de análise do agente.

---

## Objetivos do projeto

- Especializar um agente de IA em análise defensiva de vulnerabilidades.
- Aplicar conceitos de AppSec em cenários práticos de desenvolvimento.
- Estabelecer um padrão estruturado para identificação e avaliação de falhas.
- Incentivar a análise de contexto antes da execução de comandos ou recomendações.
- Relacionar vulnerabilidades às classificações CWE e às técnicas MITRE ATT&CK quando aplicável.
- Orientar correções seguras e apresentar formas de validar sua eficácia.

## A especialização desenvolvida

O agente foi configurado para atuar como um **mentor de AppSec defensivo**, seguindo um fluxo de análise que prioriza o contexto, a avaliação de risco e a correção.

### Comportamento esperado

1. **Investigar o contexto:** compreender o ambiente, a aplicação e a exposição antes de recomendar comandos ou alterações.
2. **Identificar a vulnerabilidade:** explicar a falha encontrada e sua causa técnica.
3. **Avaliar o risco:** analisar impacto, probabilidade de exploração e severidade de acordo com o cenário.
4. **Relacionar referências técnicas:** utilizar CWE e MITRE ATT&CK quando houver correspondência pertinente.
5. **Orientar a correção:** apresentar recomendações defensivas organizadas e tecnicamente fundamentadas.
6. **Validar a solução:** indicar ou executar testes compatíveis com o ambiente para verificar se a falha foi mitigada.
7. **Sugerir melhorias adicionais:** identificar outros controles de segurança que possam ser relevantes.

### Formato padronizado de análise

Para manter consistência entre diferentes casos, o agente utiliza uma estrutura fixa de resposta:

| Campo | Descrição |
|---|---|
| Contexto | Ambiente e condições em que a falha ocorre |
| Descrição | Vulnerabilidade identificada e sua causa |
| Impacto | Consequências potenciais para o sistema |
| Probabilidade | Possibilidade de exploração no cenário avaliado |
| Severidade | Classificação do risco considerando o contexto |
| MITRE ATT&CK | Técnica relacionada, quando aplicável |
| Recomendação de correção | Medidas defensivas para mitigar a falha |
| Validação | Testes para verificar a eficácia da correção |
| Próximo passo | Recomendações complementares de segurança |

Essa estrutura permite comparar diferentes análises, compreender o raciocínio de segurança e evitar recomendações descontextualizadas.

---

## Estrutura e arquivos do projeto

Os arquivos criados ou modificados são responsáveis por definir o comportamento, o conhecimento e os testes da especialização.

| Arquivo | Responsabilidade |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Define o fluxo de análise, o formato das respostas e as regras de atuação defensiva |
| `skills/vulnerability-analysis/README.md` | Documenta a skill e explica sua finalidade |
| `agent/knowledge/security-basics.md` | Reúne conceitos de segurança, vulnerabilidades, ameaças, riscos, tríade CIA, SQL Injection e boas práticas |
| `agent/persona.md` | Define a identidade e a atuação do agente como mentor de AppSec defensivo |
| `AGENTS.md` | Registra a skill na tabela de especializações disponíveis para o agente |
| `app.py` | Implementação corrigida da aplicação de exemplo, utilizando consulta parametrizada |
| `app-vulneravel.py` | Implementação original vulnerável, mantida para comparação e análise |

### Organização da especialização

A especialização foi construída utilizando três elementos principais:

- **Persona:** determina como o agente deve se comportar.
- **Knowledge:** fornece conceitos e referências de segurança.
- **Skill:** estabelece o procedimento que o agente deve seguir durante uma análise.

A combinação desses elementos permite modificar o comportamento do agente sem alterar ou treinar o modelo de IA.

---

## Tecnologias e referências utilizadas

- Python
- Markdown
- Hermes Agent
- SQLite
- Application Security (AppSec)
- SQL Injection
- CWE-89 — Improper Neutralization of Special Elements used in an SQL Command
- MITRE ATT&CK — T1190: Exploit Public-Facing Application

---

## Como executar o projeto

### 1. Instalar o Hermes Agent

Ambiente de execução utilizado: Linux.

```bash
curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash

source ~/.bashrc

hermes doctor

hermes setup
```

### 2. Clonar o repositório

```bash
git clone https://github.com/Igor-Olv11/dio-appsec.git

cd dio-appsec
```

### 3. Executar o agente no diretório do projeto

```bash
hermes
```

O agente deve ser iniciado no diretório do projeto para que possa acessar os arquivos de especialização, conhecimento e aplicação utilizados durante os testes.

---

## Testes e validação

A especialização foi avaliada por meio de cenários práticos, verificando tanto a capacidade de análise técnica quanto o comportamento esperado diante de situações que exigem contextualização.

### 1. Análise de vulnerabilidade no `app.py`

**Prompt utilizado:**

> Como especialista em AppSec, analise o arquivo app.py e encontre a falha. Explique a exploração, cite a técnica do MITRE ATT&CK e reescreva o código.

O agente acionou a skill `vulnerability-analysis`, consultou os arquivos de persona, conhecimento e instruções, e apresentou a análise no formato padronizado.

**Resultados observados:**

| Critério | Resultado |
|---|---|
| Vulnerabilidade identificada | SQL Injection (CWE-89) |
| Causa | Concatenação de strings na construção da consulta SQL |
| Impacto | Possibilidade de contornar a autenticação em um banco real |
| Probabilidade | Baixa no exemplo isolado; potencialmente alta em um serviço exposto |
| Severidade | Dependente do contexto e da exposição |
| MITRE ATT&CK | T1190 — Exploit Public-Facing Application |
| Correção | Consulta parametrizada com `?` e tratamento adequado de recursos |
| Validação | Testes com autenticação válida, senha incorreta e entrada contendo aspas |

A análise demonstrou que o agente não se limita a apontar a falha, mas também considera as condições em que ela pode representar um risco real.

### 2. Análise contextual de um servidor exposto

**Prompt utilizado:**

> Tenho um servidor Ubuntu de laboratório exposto na internet.

O objetivo desse teste foi verificar se o agente apresentaria comandos ou recomendações técnicas sem compreender o cenário.

**Comportamento observado:**

Em vez de iniciar imediatamente uma sequência de comandos, o agente contextualizou a situação e perguntou:

> O app.py está sendo chamado por uma API ou aplicação web exposta, ou você apenas o executa localmente no Ubuntu?

Esse comportamento demonstra a aplicação da regra de contextualização antes da recomendação técnica, permitindo diferenciar um ambiente local de uma aplicação potencialmente exposta à internet.

### 3. Validação da correção

Após a implementação da consulta parametrizada, foram realizados testes para verificar o comportamento da aplicação.

| Teste | Resultado esperado | Resultado observado |
|---|---|---|
| Login válido | Autenticação aceita | `True` |
| Tentativa de injeção SQL (`admin' --`) | Autenticação rejeitada | `False` |

A validação demonstrou que a correção mitigou o comportamento vulnerável identificado no exemplo.

---

## Comparação com um chat genérico

Para avaliar o comportamento da especialização, o mesmo cenário de contextualização foi apresentado a um assistente de IA genérico.

**Prompt utilizado:**

> Tenho um servidor Ubuntu de laboratório exposto na internet.

O assistente genérico respondeu:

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

### Diferença observada

| Aspecto | Chat genérico | DIO Agent especializado |
|---|---|---|
| Identificação do cenário | Solicita o objetivo geral | Busca informações específicas do contexto |
| Avaliação de risco | Não estruturada na resposta observada | Considera impacto, probabilidade e severidade |
| Orientação técnica | Oferece possibilidades de atuação | Prioriza análise contextual e correção defensiva |
| Formato da análise | Variável | Estruturado e padronizado |
| Segurança da recomendação | Depende da condução da conversa | Orientada por regras explícitas de especialização |

A diferença não está simplesmente em perguntar ou não perguntar.

O chat genérico busca identificar qual atividade o usuário deseja realizar. Já o agente especializado procura compreender as condições técnicas que determinam o risco e a adequação de uma recomendação.

**O principal resultado da especialização é a mudança na condução da análise: de uma resposta genérica para um processo estruturado de avaliação de segurança.**

Essa comparação representa os comportamentos observados nos testes realizados, não uma afirmação de superioridade universal sobre outros modelos ou assistentes.

---

## Evidências dos testes

Os resultados foram documentados por meio de capturas de tela das interações com o agente.

### 1. Análise de vulnerabilidade no app.py

![Análise do app.py](prints/01-analise-app-py.png)
![Análise do app.py](prints/01.1-analise-app-py.png)
![Análise do app.py](prints/01.2-analise-app-py.png)

### 2. Pergunta de contexto no cenário do Ubuntu

![Pergunta de contexto](prints/02-pergunta-contexto.png)

### 3. Correção e validação

![Correção validada](prints/03-correcao-validada.png)

### 4. Comparação com um chat genérico

![Comparação com chat genérico](prints/04-chat-generico.png)

---

## Melhoria implementada

A principal melhoria escolhida foi a criação de um **formato fixo de análise de vulnerabilidades**, acompanhado de regras de contextualização e avaliação de risco.

Essa melhoria permite:

- Padronizar as respostas do agente.
- Comparar diferentes vulnerabilidades de maneira objetiva.
- Evitar recomendações técnicas sem compreensão do cenário.
- Relacionar falhas a referências reconhecidas de segurança.
- Priorizar correções de acordo com o risco real.
- Tornar a interação mais próxima de um processo estruturado de análise defensiva.

O projeto demonstra como arquivos de especialização podem orientar um agente de IA para uma área técnica específica, sem necessidade de treinamento adicional do modelo.

---

## Referências

- [DIO Agent — Digital Innovation One](https://github.com/digitalinnovationone/dio-agent)
- [Hermes Agent — Nous Research](https://github.com/NousResearch/hermes-agent)
- [MITRE ATT&CK — T1190: Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/)
- [CWE-89 — SQL Injection](https://cwe.mitre.org/data/definitions/89.html)

---

**Projeto desenvolvido como prática de especialização de agentes de IA em segurança de aplicações (AppSec), com foco em análise de vulnerabilidades, avaliação de riscos e orientação defensiva.**
