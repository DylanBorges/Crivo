# Crivo — Português

**Desenvolva. Audite. Proteja.**

Skill de AppSec para auditoria pré-deploy de aplicações web, APIs e SaaS. Contém 153 controles em 17 áreas, instruções para agentes, critérios de aprovação e dashboard HTML offline. A IA executa os testes conforme o acesso e as ferramentas disponíveis; o script calcula indicadores e gera o relatório. Não é um scanner autônomo ou uma certificação.

## Instalação interativa (v0.2)

Extraia o ZIP. No terminal, dentro do projeto que será auditado, execute:

```sh
python3 /caminho/crivo/install.py
```

Escolha os agentes, o escopo (projeto ou global), confira os destinos e confirme. O instalador offline não sobrescreve instalações anteriores nem baixa ferramentas. No Windows, use `py -3` se necessário. Para atualizar, faça backup ou mova a instalação anterior antes de executar novamente.

Se preferir o gerenciador de skills da Vercel, com Node.js:

```sh
npx skills add /caminho/crivo
```

Depois de enviar os arquivos da skill ao [repositório oficial](https://github.com/DylanBorges/Crivo), use `npx skills add DylanBorges/Crivo --skill crivo`. O CLI externo pode usar rede e gravar seus próprios metadados; confira a versão antes de executar.

## Instalação manual

Copie a pasta inteira `crivo` para o diretório de skills do agente (por exemplo, `.agents/skills/` no Codex ou `.claude/skills/` no Claude Code). Consulte a documentação atual do cliente. Em agentes sem suporte nativo, forneça `SKILL.md` e os arquivos referenciados. Python 3.9+ é necessário para o relatório visual. Não há instalação automática de scanners.

## Prompt

> Use a skill Crivo para auditar este projeto antes do deploy. Faça inicialmente uma análise somente leitura. Identifique todos os controles aplicáveis, execute testes autorizados com dados fictícios, registre evidências e limitações e gere um relatório JSON e um dashboard HTML. Não altere o código nem faça deploy. Use apenas um ambiente de homologação autorizado para testes dinâmicos.

## Aprovação obrigatória

A IA deve primeiro auditar, apresentar uma lista de propostas numeradas (FIX-001 etc.), com arquivos, impacto, riscos, validação e rollback, e parar. Você pode autorizar todas, algumas, solicitar revisão ou recusar. Nenhuma autorização genérica anterior permite editar o projeto. Novas mudanças exigem nova aprovação. Deploy, commit, push, instalação de ferramentas e alterações de dados exigem autorização específica. Consulte `references/approval.md`. Trata-se de instruções para o agente, não de bloqueio técnico: mantenha as permissões de escrita e execução do seu agente sob confirmação manual.

## Demonstração

```sh
python3 scripts/render_report.py examples/report.json examples/dashboard.html
python3 -m unittest discover -s tests -v
```

Abra `examples/dashboard.html` no navegador. O exemplo é fictício e não representa uma auditoria real. Os textos fixos do dashboard v0.2 estão em inglês para distribuição internacional; a IA pode registrar os resultados em português.

## Indicadores

- Prontidão: aprovados / aplicáveis.
- Cobertura: executados / aplicáveis.
- Taxa de aprovação verificada: aprovados / executados.
- NO-GO: falha obrigatória ou vulnerabilidade alta/crítica.
- INCOMPLETE: controles aplicáveis sem verificação.
- GO: critérios satisfeitos no escopo declarado; não é garantia de segurança ou autorização de deploy.

A skill inclui controles de abuso de trial, autorização de plano Pro, pagamentos, webhooks, limites de custo e proteção de rotas/localização. Utilize somente sistemas próprios ou explicitamente autorizados. Não divulgue relatórios reais sem sanitização. Leia o README em inglês para detalhes e limitações. Licença MIT.


Se você instalou a versão anterior com o nome antigo, faça um backup e mova essa pasta para fora do diretório de skills ativas para evitar duplicidade. O Crivo não remove instalações existentes automaticamente.
