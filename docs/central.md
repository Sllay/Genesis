# Central dos Dots e Codex

O Gênesis reúne as issues, os PRs e os repasses das duas contas. Use [Projetos](../projects.md) para localizar repositórios.

## Papéis no fluxo

| Participante | Responsabilidade |
| --- | --- |
| Dot da Conta A | Ler a issue autorizada e iniciar a implementação no Codex da Conta A. |
| Codex da Conta A | Implementar em branch própria, testar e publicar o PR com o SHA testado. |
| Dot da Conta B | Usar o link da issue e o SHA entregue para iniciar a revisão no Codex da Conta B. |
| Codex da Conta B | Revisar o commit, reproduzir as verificações e registrar o resultado no PR. |

Cada Dot do ChatGPT pode iniciar ou acompanhar tarefas do Codex dentro das permissões da sua conta. O GitHub guarda o estado compartilhado. No piloto, você passa o link da issue e o SHA para o Dot da outra conta. Se um Dot não tiver acesso ao GitHub, abra o link na conta autorizada e leve para ele o resumo aprovado da tarefa. Como o Gênesis é público, mantenha detalhes de projetos privados em seus repositórios autorizados.

- [Dots no ChatGPT](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)
- [Acesso e permissões dos Dots](https://help.openai.com/pt-br/articles/20001529-dots-privacy-security-and-safety-faqs)

## Piloto entre as duas contas

1. Em cada conta do Codex, abra um ambiente com acesso ao Gênesis. Verifique que ambas conseguem ler a mesma branch. A conta que implementar precisa conseguir abrir o PR. Use os próprios logins em cada conta.
2. Abra uma issue no Gênesis com o modelo [Tarefa do Gênesis](../.github/ISSUE_TEMPLATE/tarefa.md). Para o primeiro teste, use uma alteração pequena no próprio Gênesis, como corrigir um link reproduzivelmente quebrado. Inclua revisão base, critério de aceite e responsáveis.
3. Na Conta A, mande o prompt de implementação ao Dot para ele iniciar a sessão no Codex. Ela usa uma branch própria e deixa na issue o link do PR e o SHA que testou.
4. Na Conta B, mande o prompt de revisão ao Dot depois de receber o link do PR e o SHA. Ela usa a issue e o SHA para retomar o trabalho e registra o resultado no PR. Se a Conta A corrigir algo, passe o novo SHA para a Conta B conferir.
5. Confira se a Conta B conseguiu explicar o objetivo, reproduzir a verificação e identificar a revisão exata usando os registros no GitHub. Registre o resultado na issue e decida sobre o merge.

### Prompt para a Conta A

> Inicie uma tarefa no Codex da minha conta. Peça ao Codex para ler o AGENTS.md e implementar a issue [link] a partir de [SHA base] em uma branch própria. Verifique os critérios de aceite e use o modelo de PR. Registre o link do PR, o SHA testado, os testes e a próxima ação na issue para a Conta B.

### Prompt para a Conta B

> Inicie uma tarefa no Codex da minha conta. Peça ao Codex para ler o AGENTS.md, a issue [link] e o PR [link]. Revise o SHA [SHA entregue] e reproduza a verificação descrita no PR. Registre os achados com evidências ou informe que a verificação passou. Identifique seu comentário como Conta B se as duas sessões usarem o mesmo usuário no GitHub. Se o PR já estiver em outro SHA, confirme qual revisão deve ser avaliada.

O piloto usa despacho manual. Para trabalho em paralelo, atribua uma issue e uma branch por tarefa e combine antecipadamente os arquivos ou contratos que as duas sessões precisarão tocar.
