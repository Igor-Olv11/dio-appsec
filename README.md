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