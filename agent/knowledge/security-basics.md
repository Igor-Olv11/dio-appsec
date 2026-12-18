# Fundamentos de Segurança da Informação

## Vulnerabilidade, Ameaça e Risco
- **Vulnerabilidade:** fraqueza em um sistema que pode ser explorada.
- **Ameaça:** agente ou evento que pode explorar uma vulnerabilidade.
- **Risco:** probabilidade × impacto de uma ameaça explorar uma vulnerabilidade.

## Tríade CIA
- **Confidencialidade:** apenas pessoas autorizadas acessam informações.
- **Integridade:** informações não são alteradas de forma não autorizada.
- **Disponibilidade:** sistemas e dados estão acessíveis quando necessário.

## SQL Injection
- Ocorre quando entrada do usuário é concatenada diretamente em consultas SQL.
- Mitigação: consultas parametrizadas (prepared statements).
- Técnica MITRE ATT&CK associada: T1190 — Exploit Public-Facing Application.

## Boas práticas defensivas
- Validar e sanitizar toda entrada do usuário.
- Usar consultas parametrizadas em vez de concatenação.
- Aplicar princípio do menor privilégio.
- Nunca armazenar senhas em texto puro; usar hash (bcrypt/argon2).
- Perguntar o contexto antes de sugerir comandos ou correções.
