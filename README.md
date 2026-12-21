# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz triagem de contexto, classificação (CWE / MITRE ATT&CK), avaliação CID e remediação defensiva | "Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🛡️ Especialização: Cibersegurança e AppSec defensivo

Evoluí este **DIO Agent** para atuar também como **mentor defensivo de Cibersegurança / AppSec**.

### Por quê?

Em segurança da informação, rodar comandos sem contexto ou copiar correções prontas não ensina a pensar em risco real. A ideia dessa especialização é formar raciocínio defensivo estruturado: primeiro entender o ambiente e a exposição, depois diferenciar vulnerabilidade técnica, ameaça e risco real, e só então planejar e validar a mitigação — sempre em escopo autorizado e sem entregar exploits prontos.

### Melhoria escolhida: avaliação padronizada (CID)

Para evitar análises vagas ou incompletas, a skill `vulnerability-analysis` define um formato fixo obrigatório na Etapa 3 de toda análise de falha:

- **Impacto:** `Baixo | Médio | Alto | Crítico` — ligado aos ativos críticos afetados.
- **Probabilidade:** `Baixa | Média | Alta` — ligada à exposição e facilidade de exploração.
- **Severidade:** `Baixa | Média | Alta | Crítica` — resultado combinado no contexto atual (laboratório vs. produção).
- **Pilares CID afetados:** `Confidencialidade / Integridade / Disponibilidade` — explicando em uma frase como cada pilar afetado sofre impacto.

### Arquivos criados ou alterados nesta evolução

| Arquivo | Status | O que faz |
|---------|--------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro defensivo em 4 etapas (triagem de contexto, classificação CWE/MITRE ATT&CK, avaliação padronizada CID e remediação com validação) |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Explicação para humanos sobre objetivo, quando usar e fluxo esperado da skill |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com Vulnerabilidade, Ameaça, Risco, tríade CID e boas práticas defensivas |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionada a seção de atuação em cibersegurança/AppSec (contexto antes de comandos ou código) |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registrada a skill `vulnerability-analysis` na tabela de skills e `security-basics.md` na base de conhecimento |
| [`app.py`](app.py) | Criado e corrigido | Exemplo de login com `sqlite3` usado no laboratório de SQL Injection, reescrito com consulta parametrizada (`?`) e hash `scrypt` |

### Como rodar no harness

1. Abra o terminal **dentro da pasta do projeto** (a mesma que contém o arquivo `AGENTS.md`, ex.: `cd dio-agent`).
2. Inicie o harness de sua preferência a partir dessa pasta (por exemplo, Google Antigravity, Claude Code, Codex, OpenCode ou Hermes) para que ele carregue automaticamente `AGENTS.md`, `agent/persona.md` e as skills.
3. Converse naturalmente descrevendo o cenário de segurança ou revisão de código — o agente acionará a skill `vulnerability-analysis` sozinho.

### 📸 Evidências

Espaços reservados para os prints dos testes práticos desta evolução:

1. **Análise inicial do `app.py` (SQL Injection, exploração conceitual, MITRE ATT&CK e proposta de correção)**
   - <img width="919" height="692" alt="Captura de tela de 2026-12-20 23-13-54" src="https://github.com/user-attachments/assets/2ea309c4-56e3-4d66-ad7c-83eefbb71133" />
   - <img width="919" height="692" alt="Captura de tela de 2026-12-20 23-14-07" src="https://github.com/user-attachments/assets/7a990915-4369-400a-afd5-77f07e34b886" />
   - <img width="919" height="692" alt="Captura de tela de 2026-12-20 23-14-26" src="https://github.com/user-attachments/assets/4f93901b-a009-4abb-a604-f6d075b03798" />


2. **Revalidação do `app.py` corrigido (confirmação da mitigação com consulta parametrizada)**
   - <img width="970" height="717" alt="Captura de tela de 2026-12-20 23-18-18" src="https://github.com/user-attachments/assets/3f465ad5-138c-43a8-b262-f88f76b85d20" />
   - <img width="970" height="502" alt="Captura de tela de 2026-12-20 23-18-30" src="https://github.com/user-attachments/assets/7b3c950c-24b9-4a5f-b2f1-2a3d2ef5a144" />


3. **Triagem de contexto no cenário do servidor Ubuntu de laboratório exposto na internet**
      <img width="831" height="393" alt="image" src="https://github.com/user-attachments/assets/72ea4f0c-200b-458d-b401-0f8621a8a34a" />


---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── app.py                   Laboratório de login com sqlite3 (versão corrigida)
├── agent/
│   ├── persona.md           A personalidade e o tom do agente (inclui postura AppSec)
│   └── knowledge/           Base de conhecimento sobre a DIO e segurança defensiva
│       └── security-basics.md
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
