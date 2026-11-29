# Crivo

**Desenvolva. Audite. Proteja.**

**Auditoria de AppSec orientada a evidências para o desenvolvimento de software assistido por IA.**

Skill para Agentes · 153 controles base · 17 domínios · Dashboard HTML offline · Licença MIT

[English version](README.en.md) · [Dashboard de exemplo (sintético)](examples/dashboard.html) · [Instruções da skill](SKILL.md) · [Changelog](CHANGELOG.md)

---

## O que é o Crivo?

### O Significado do Nome
No sentido literal, **crivo** é uma peneira fina ou filtro utilizado para separar o material puro de impurezas, resíduos e imperfeições. Na língua portuguesa, a consagrada expressão ***"passar pelo crivo"*** significa submeter algo a um exame rigoroso, minucioso e criterioso antes de conceder aprovação final.

### No Contexto de Software
No desenvolvimento de software e segurança de aplicações (AppSec), o **Crivo** é exatamente essa barreira de qualidade: uma **skill para agentes de programação com IA** (como Antigravity, Codex, Claude Code e Gemini CLI) projetada para atuar como um **auditor de segurança e portão de prontidão pré-deploy** (*readiness gate*).

Ele não deixa código passar para produção sem antes ser filtrado através de uma análise profunda de vulnerabilidades convencionais (OWASP) e de regras críticas de negócio (lógica de assinaturas, abuso de períodos de teste gratuito, isolamento entre clientes, etc.).

---

## O que a ferramenta faz

- **Mapeamento de arquitetura:** Identifica limites de confiança (*trust boundaries*), rotas públicas e autenticadas, modelos de permissão (RBAC/ABAC) e fluxos financeiros sensíveis.
- **Verificações estáticas e de dependências:** Orienta a execução de SAST (análise estática de código), SCA (vulnerabilidades em bibliotecas de terceiros) e varredura de segredos e chaves de API expostas.
- **Lógica de negócio e abuso de SaaS:** Verifica elegibilidade de trials, aplicação de planos Pro no backend, idempotência de webhooks, limites de concorrência e quotas de APIs de terceiros dispendiosas.
- **Diferenciação clara de status:** Classifica cada controle em `pass` (aprovado com evidência), `fail` (reprovado com evidência), `blocked` (bloqueado por falta de acesso), `not_tested` (não executado) e `not_applicable` (justificado).
- **Cálculo independente de prontidão:** O script Python auxiliar calcula a cobertura, taxa de aprovação e emite o veredito final (`GO`, `NO-GO` ou `INCOMPLETE`), impedindo que a IA aprove releases com falhas mandatórias ou testes incompletos.
- **Relatório visual offline:** Gera um painel responsivo em HTML com gráficos por severidade e domínio, lista de pendências prioritárias e inventário completo de evidências — sem requisições de rede, sem dependências externas e usando apenas a biblioteca padrão do Python 3.9+.

---

## Instalação

### 1. Instalador interativo no terminal

Clone este repositório ou extraia o pacote e execute o instalador dentro do diretório do seu projeto:

```sh
git clone https://github.com/DylanBorges/Crivo.git
python3 Crivo/install.py
```

Ou execute a partir de uma pasta local extraída:

```sh
python3 /caminho/para/crivo/install.py
```

O instalador permite escolher os agentes desejados, o escopo (somente este projeto ou global para todo o PC) e confirma o plano antes da cópia. Ele é 100% offline, seguro e não sobrescreve instalações existentes. No Windows, use `py -3` ou `python` se preferir.

### 2. Via Vercel Skills CLI

Caso possua Node.js e o [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add DylanBorges/Crivo --skill crivo
```

Ou a partir de uma pasta local:

```sh
npx skills add /caminho/para/crivo
```

### 3. Instalação manual

Copie o payload da skill (`SKILL.md`, `LICENSE`, a pasta `references/` e a pasta `scripts/`) para dentro de uma pasta `crivo/` no diretório de skills do seu agente:
- **Antigravity / Codex (projeto):** `.agents/skills/crivo/`
- **Antigravity (global):** `~/.gemini/config/skills/crivo/`
- **Codex (global compartilhado):** `~/.agents/skills/crivo/`
- **Claude Code:** `.claude/skills/crivo/` (projeto) ou `~/.claude/skills/crivo/` (global)

### Atualização e migração

Para atualizar para uma nova versão, faça backup ou renomeie a pasta da instalação anterior antes de executar o instalador. O Crivo não remove arquivos anteriores silenciosamente.

---

## Como usar

No chat com seu agente de IA (Antigravity, Codex, Claude, etc.), utilize o seguinte comando/prompt:

> Use a skill Crivo para auditar este repositório antes do deploy. Inicie com uma análise estática em modo somente leitura. Mapeie a arquitetura e os controles aplicáveis, verifique segredos, dependências e regras de autorização/negócio. Registre evidências e limitações para cada controle. Não faça alterações no código nem execute deploy. Gere o arquivo de resultados JSON e o dashboard HTML em uma pasta privada. Se houver ambiente de homologação autorizado e seguro, realize testes dinâmicos apenas dentro do escopo permitido.

### Para testar o dashboard de exemplo:

Na raiz deste repositório:

```sh
python3 scripts/render_report.py examples/report.json examples/dashboard.html
python3 -m unittest discover -s tests -v
```

Abra `examples/dashboard.html` em qualquer navegador para visualizar o painel gerado com dados sintéticos de demonstração.

---

## Protocolo de Aprovação Humana Mandatório

O Crivo adota uma filosofia de segurança estrita: **o auditor não altera o sistema sem autorização prévia e numerada.**

Mesmo que você diga *"audite e corrija tudo"*, o agente deve:
1. Executar a auditoria e identificar as falhas.
2. Apresentar um plano de remediação estruturado com identificadores únicos (ex: `FIX-001`, `FIX-002`), detalhando arquivos afetados, impacto, riscos operacionais, forma de validação e estratégia de rollback.
3. **Parar a execução** e aguardar sua resposta autorizando expressamente quais itens podem ser implementados.
4. Nenhuma alteração de código, migração de banco, deploy ou instalação de ferramentas pode ser realizada sem o seu aval explícito para aquele conjunto de correções.

Consulte o [protocolo detalhado de aprovação](references/approval.md) para mais detalhes.

---

## Pontuação e Veredito (Readiness Gate)

- **Prontidão (Readiness):** `Aprovados / Aplicáveis`
- **Cobertura (Coverage):** `Executados / Aplicáveis`
- **Taxa de aprovação verificada:** `Aprovados / Executados`

### Critérios do Portão:
- **`NO-GO`**: Emitido se houver qualquer falha em controle obrigatório (*mandatory*) ou se for identificada qualquer vulnerabilidade de severidade crítica ou alta.
- **`INCOMPLETE`**: Emitido quando ainda existem controles aplicáveis que não foram verificados ou testados.
- **`GO`**: Recomendação emitida apenas quando todos os controles aplicáveis do escopo foram executados com sucesso e sem bloqueadores. *(Nota: O veredito GO é uma recomendação técnica de prontidão para o escopo avaliado, não uma garantia absoluta de ausência de falhas nem uma autorização automática de deploy).*

---

## Estrutura do Repositório

```text
Crivo/
  SKILL.md                     # Instruções do fluxo de trabalho e metadados da skill
  install.py                   # Instalador interativo offline para múltiplos agentes
  README.md                    # Documentação principal em Português (PT-BR)
  README.en.md                 # Documentação em Inglês (English)
  CHANGELOG.md                 # Registro histórico de versões e mudanças
  LICENSE                      # Licença MIT
  .gitignore                   # Arquivos ignorados pelo Git
  .gitattributes               # Padronização de quebras de linha e codificação
  .github/
    workflows/ci.yml           # Pipeline de testes e integração contínua (GitHub Actions)
  references/
    approval.md                # Protocolo de aprovação humana e máquina de estados
    business-logic.md          # Guia de testes de lógica de negócio e abuso de SaaS
    catalog.json               # Catálogo base com 153 controles em 17 domínios
    execution.md               # Playbook de execução, modelagem de ameaças e escopo
    report-format.md           # Esquema e contrato de dados do relatório JSON
  scripts/
    render_report.py           # Validador de métricas e gerador de dashboard HTML offline
  examples/
    report.json                # Exemplo sintético de auditoria
    dashboard.html             # Painel HTML gerado a partir do exemplo sintético
  tests/
    test_install.py            # Testes unitários do instalador
    test_report.py             # Testes unitários do gerador e validador de relatórios
```

---

## Padrões de Referência e Limitações

Inspirado nas melhores práticas da indústria:
- [OWASP ASVS 5.0](https://asvs.owasp.org/) (Application Security Verification Standard)
- [OWASP WSTG](https://owasp.org/www-project-web-security-testing-guide/) (Web Security Testing Guide)
- [OWASP API Security Top 10](https://api-security.owasp.org/)
- [OWASP GenAI Security](https://genai.owasp.org/)
- [NIST SSDF](https://csrc.nist.gov/projects/ssdf) (Secure Software Development Framework)

O Crivo é um framework de apoio e validação metodológica. O validador atesta a consistência estrutural e a integridade das métricas do relatório; a autenticidade e profundidade das evidências dependem da execução cuidadosa do revisor e das ferramentas utilizadas.

---

## Contribuição

Propostas de novos controles, melhorias no relatório e testes de regressão são bem-vindas. Abra uma issue ou envie um Pull Request mantendo o estilo de código e testes com dados sintéticos. Nunca inclua credenciais reais, rotas proprietárias ou dados pessoais em contribuições.

Licença [MIT](LICENSE).
