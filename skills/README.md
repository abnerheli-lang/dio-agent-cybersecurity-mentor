# DIO Agent — Mentor de Cibersegurança e Revisão DevSecOps

> **Aviso Ético e Escopo Educacional:** Todo o estudo, os cenários e os testes documentados neste repositório foram conduzidos exclusivamente em ambiente de laboratório isolado, com finalidade estritamente educacional para compreensão de mecanismos de ataque, detecção e defesa cibernética.

## Sobre a Especialização

Este projeto evolui o repositório base [`digitalinnovationone/dio-agent`](https://github.com/digitalinnovationone/dio-agent) para transformar o agente em um **Mentor de Cibersegurança (AppSec & InfraSec)**.

Em vez de responder diretamente com comandos ou soluções soltas sem avaliar o cenário, o agente atua de forma investigativa e estruturada:
1. **Investiga o contexto** (ativo, ambiente, exposição, privilégios, dados sensíveis e controles existentes) antes de sugerir qualquer intervenção;
2. **Avalia o risco** com base na tríade **CIA** (Confidencialidade, Integridade e Disponibilidade), classificando **Probabilidade**, **Impacto** e **Severidade**;
3. **Mapeia referências técnicas** (CWE, OWASP Top 10 e MITRE ATT&CK);
4. **Orienta contenção, correção definitiva e validação** em laboratório.

---

## Arquivos Criados e Alterados

| Arquivo | Tipo | Finalidade |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro comportamental que exige coleta de contexto antes da remediação e padroniza o parecer técnico de risco. |
| `skills/vulnerability-analysis/README.md` | Criado | Documentação explicativa da skill de análise de vulnerabilidades e seus gatilhos de uso. |
| `skills/devsecops-code-review/SKILL.md` | Criado | **Melhoria escolhida:** checklist preventivo (*Pre-Merge Gate*) para auditar alterações de código antes do deploy em produção. |
| `skills/devsecops-code-review/README.md` | Criado | Documentação da skill de revisão preventiva DevSecOps. |
| `agent/knowledge/security-basics.md` | Criado | Base conceitual com definições de ativo, vulnerabilidade, ameaça, risco, tríade CIA, matriz de severidade e boas práticas. |
| `agent/persona.md` | Alterado | Inclusão da postura de mentor sênior de cibersegurança, diretrizes éticas/defensivas e triagem investigativa. |
| `AGENTS.md` | Alterado | Registro das skills `vulnerability-analysis` e `devsecops-code-review` na tabela de roteamento do agente. |
| `lab/app_vulneravel.py` e `lab/app_corrigido.py` | Criado | Scripts controlados de laboratório utilizados para testar e validar a mitigação de SQL Injection. |

---

## Melhoria Implementada: Gate Preventivo DevSecOps (`devsecops-code-review`)

Como evolução adicional ao fluxo principal, foi implementada a skill `devsecops-code-review` para atuar na revisão de alterações de código antes do *merge* ou deploy em produção (*Shift-Left Security*), inspecionando:
- Segredos ou credenciais *hardcoded*;
- Injeções e validação insuficiente de entrada;
- Falhas de autenticação ou autorização;
- Exposição de *stack traces* ou dados sensíveis em logs;
- Configurações inseguras ou criptografia fraca.

A revisão encerra com um parecer objetivo de *gate* (`APROVADO`, `APROVADO COM RESSALVAS` ou `BLOQUEADO - CORREÇÃO OBRIGATÓRIA`) e orientação prática de correção.

---

## Como Executar no Hermes (Terminal do VS Code)

1. Clone o repositório e abra o terminal **na pasta raiz do projeto**:
   ```bash
   git clone [https://github.com/abnerheli-lang/dio-agent-cybersecurity-mentor.git](https://github.com/abnerheli-lang/dio-agent-cybersecurity-mentor.git)
   cd dio-agent-cybersecurity-mentor
   ```
2. Inicie o Hermes na pasta do projeto para carregar `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e as skills em `skills/`:
   ```bash
   hermes
   ```
3. Conduza os testes no terminal:
   - Solicite a análise de `lab/app_vulneravel.py` como especialista em AppSec, com explicação da exploração e mapeamento MITRE ATT&CK;
   - Valide a correção em `lab/app_corrigido.py` (consulta parametrizada);
   - Descreva um cenário de infraestrutura (como um servidor Ubuntu de laboratório exposto na internet) e verifique as perguntas de contexto feitas antes de sugerir comandos.

---

## Evidências dos Testes em Laboratório

### 1. Análise do Código Vulnerável (`lab/app_vulneravel.py`)
![Detecção do SQL Injection no Código Vulnerável](images/01-analise-app-vulneravel.jpg)

### 2. Validação da Correção (`lab/app_corrigido.py`)
![Confirmação da Mitigação com Consulta Parametrizada](images/02-validacao-app-corrigido.jpg)

### 3. Triagem de Contexto em Servidor Exposto
![Agente Priorizando a Coleta de Contexto em Infraestrutura](images/03-perguntas-contexto-ubuntu.jpg)
