# Projetos de longa duração

O Gênesis deve ajudar uma sessão nova a retomar o trabalho e transformar erros recorrentes em verificações. O Git guarda a versão dos documentos. Issues e PRs registram a execução, as evidências e as revisões.

## Onde guardar cada coisa

| Informação | Local e ciclo de vida |
| --- | --- |
| Padrões compartilhados, modelos e catálogo | Gênesis. Cada projeto registra qual tag ou commit do padrão adotou. Mudanças entram por PR e os projetos atualizam quando puderem validar a nova versão. |
| Instruções de trabalho | `AGENTS.md` curto na raiz de cada projeto, com comandos e links para a documentação. Instruções locais podem detalhar regras por diretório. |
| Decisões duráveis | `docs/decisions/` do projeto. Um ADR registra contexto, alternativas, decisão, consequências e status. Quando a decisão mudar, o novo ADR aponta para o anterior e o anterior aponta para o substituto. |
| Entregas com várias etapas | `docs/plans/` do projeto. Cada plano registra objetivo, critérios de aceite, etapas, progresso, desvios, decisões e evidências. `PLANS.md` explica como manter esses planos. Após a entrega, arquive o plano com o resultado e os links. |
| Erros relevantes e incidentes | Registro junto ao projeto afetado, com impacto, fatores que contribuíram, correção e ações com responsáveis. Publique no Gênesis apenas o padrão reutilizável e adequado à visibilidade pública. |
| Contratos, comandos operacionais e recuperação | Documentação junto ao código ou serviço que os executa. A revisão do PR inclui a atualização desses documentos quando a mudança afeta o comportamento descrito. |

A estrutura segue o relato da OpenAI sobre usar `AGENTS.md` como índice e manter a documentação estruturada no repositório. Os planos vivos seguem o exemplo de ExecPlans. [Harness engineering](https://openai.com/index/harness-engineering/) · [ExecPlans](https://developers.openai.com/cookbook/articles/codex_exec_plans)

## Fluxo entre sessões

1. **Preparar.** Abra a issue com objetivo, escopo, revisão base, dependências e critério de aceite. Antes de editar, a sessão lê o índice do projeto e consulta os ADRs, planos e incidentes relevantes. Worktrees isolam alterações locais. A issue identifica quem faz cada parte e em qual revisão.
2. **Executar.** Atualize o plano ao terminar uma etapa ou descobrir algo que mude a abordagem. Registre links estáveis para commits, PRs e testes. Se houver sobreposição de arquivos, combine a ordem antes de prosseguir.
3. **Repassar.** Informe a revisão exata, o que já foi verificado, os bloqueios e a primeira ação seguinte. A segunda conta retoma no próprio chat dedicado, com a issue e os documentos vinculados.
4. **Revisar.** A segunda conta confere o diff da revisão indicada, os critérios de aceite e as decisões relevantes. Vincule os achados ao PR. Mantenha a decisão de merge com o responsável pelo projeto.
5. **Prevenir recorrência.** Para uma falha relevante, abra uma ação rastreável e associe uma proteção verificável. Use teste de regressão, validação de contrato, lint, checagem de processo ou ensaio de recuperação conforme a causa. Feche a ação quando houver evidência de que a proteção funciona.
6. **Manter.** Ao concluir cada entrega, arquive planos finalizados e atualize links e ADRs substituídos. Revise periodicamente ações vencidas, documentos desatualizados e tipos de falha repetidos.

Exemplo. Uma sessão repete uma cobrança após um timeout. O registro identifica a condição, o ADR define o contrato de idempotência e um teste verifica que repetir a mesma solicitação gera uma única cobrança. O PR vincula essas três evidências. [Google SRE sobre pós-incidentes](https://sre.google/workbook/postmortem-culture/)

## Ordem de integração

| Etapa | Integração | Como comprovar que funciona |
| --- | --- | --- |
| 1. Piloto | Criar modelos versionados de ADR, plano e pós-incidente. Adotar em um projeto real com uma entrega dividida entre as duas contas. | A segunda sessão retoma pela issue, pelo plano e pelo SHA, sem precisar do chat anterior. |
| 2. Verificações | GitHub Actions para rodar os testes do projeto, validar links relativos e verificar campos mínimos dos documentos. Definir checks obrigatórios com rulesets depois de verificar que funcionam no repositório piloto. | Uma PR com o teste de regressão falhando fica impedida de entrar. |
| 3. Visão compartilhada | GitHub Projects para acompanhar issues de vários repos, responsáveis e dependências. O quadro referencia as issues e o histórico permanece no Git. | A mesma visão mostra as duas tarefas e qual delas bloqueia a outra. |
| 4. Despacho automatizado | Em pausa: só voltar a avaliar API ou `codex exec` após autorização explícita. Usar Symphony como referência de orquestração por issues. Definir identidade, permissões, orçamento, limites de concorrência, cancelamento e revisão antes do piloto. | Um disparo repetido reaproveita a mesma execução ou identifica a duplicata. Uma falha deixa estado suficiente para retomada. |

[Rulesets do GitHub](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets) · [GitHub Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects) · [Codex como plataforma](https://developers.openai.com/blog/codex-as-a-platform) · [Symphony](https://openai.com/index/open-source-codex-orchestration-symphony/)
