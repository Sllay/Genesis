# Central dos Dots e Codex

O Gênesis reúne referências compartilhadas e acompanha o trabalho das duas contas. Use [Projetos](../projects.md) para localizar repositórios. Use o catálogo abaixo para localizar os Dots que uma sessão precisa consultar ou usar.

## Catálogo de Dots

| Nome | Origem | Revisão ou versão | Instruções de uso | Quem tem acesso |
| --- | --- | --- | --- | --- |
| A cadastrar | — | — | — | — |

Cadastre cada Dot depois de confirmar onde ele fica, o que faz e quais contas conseguem usá-lo. Para arquivos versionados, indique o repositório, o caminho e a revisão. Para um recurso de outra plataforma, indique o link e como confirmar o acesso em cada conta. Como o Gênesis é público, guarde referências e instruções privadas no projeto autorizado.

## Piloto entre as duas contas

1. Em cada conta do Codex, abra um ambiente com acesso ao Gênesis. Verifique que ambas conseguem ler a mesma branch. A conta que implementar precisa conseguir abrir o PR. Use os próprios logins em cada conta.
2. Abra uma issue no Gênesis com o modelo [Tarefa do Gênesis](../.github/ISSUE_TEMPLATE/tarefa.md). Para o primeiro teste, use uma alteração pequena no próprio Gênesis, como cadastrar um Dot público já confirmado ou corrigir um link reproduzivelmente quebrado. Inclua revisão base, critério de aceite e responsáveis.
3. Na Conta A, inicie a sessão com o prompt de implementação abaixo. Ela usa uma branch própria e deixa na issue o link do PR e o SHA que testou.
4. Na Conta B, inicie a sessão com o prompt de revisão. Ela usa a issue e o SHA para retomar o trabalho e registra o resultado no PR. Se a Conta A corrigir algo, passe o novo SHA para a Conta B conferir.
5. Confira se a Conta B conseguiu explicar o objetivo, reproduzir a verificação e identificar a revisão exata usando os registros no GitHub. Registre o resultado na issue e decida sobre o merge.

### Prompt para a Conta A

> Leia o AGENTS.md. Implemente a issue [link] a partir de [SHA base] em uma branch própria. Verifique os critérios de aceite e use o modelo de PR. Registre o link do PR, o SHA testado, os testes e a próxima ação na issue para a Conta B.

### Prompt para a Conta B

> Leia o AGENTS.md, a issue [link] e o PR [link]. Revise o SHA [SHA entregue] e reproduza a verificação descrita no PR. Registre os achados com evidências ou informe que a verificação passou. Identifique seu comentário como Conta B se as duas sessões usarem o mesmo usuário no GitHub. Se o PR já estiver em outro SHA, confirme qual revisão deve ser avaliada.

O piloto usa despacho manual. Para trabalho em paralelo, atribua uma issue e uma branch por tarefa e combine antecipadamente os arquivos ou contratos que as duas sessões precisarão tocar.
