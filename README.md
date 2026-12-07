# Gênesis

Central de coordenação para vários projetos e duas sessões do Codex. O GitHub guarda as tarefas, decisões e entregas. Cada conta abre a sua sessão e recebe o link ou o conteúdo da tarefa. Os chats do ChatGPT também podem produzir especificações, critérios de aceite e análises para registrar nas issues.

## Comece aqui

1. Em cada conta do Codex, conecte o GitHub e confirme acesso ao Gênesis e aos projetos autorizados. Para coordenar trabalho confidencial, use um repositório privado para as issues e os documentos da entrega. Se usar identidades GitHub diferentes, dê acesso a ambas.
2. Registre os projetos em `projects.md`. Copie `AGENTS.project.md` para a raiz de cada projeto como `AGENTS.md`, adaptando comandos e mesclando instruções já existentes.
3. Abra uma issue de coordenação no Gênesis. Se o trabalho envolver código em outro repositório, abra as issues de execução no repositório correspondente e vincule-as à issue central.
4. Inicie uma sessão em cada conta, usando a tarefa do projeto e o modelo abaixo. Para trabalho paralelo, atribua tarefas com escopos independentes, cada uma com sua própria branch ou worktree. Se houver dependência, a segunda sessão revisa o PR ou aguarda a revisão base combinada.
5. Cada sessão registra sua entrega no PR, com testes e pendências. Você decide quando integrar. Use a issue central para acompanhar os PRs e encerrar o trabalho.

## Mensagem inicial para cada sessão

> Leia o AGENTS.md do repositório. Trabalhe na issue [link] do projeto [owner/repo] a partir de [branch ou SHA]. Seu papel é [implementar ou revisar]. Siga o escopo e os critérios de aceite da issue. Ao concluir, registre o que fez, o que verificou e o que a próxima sessão precisa saber. Se o link estiver inacessível, peça o conteúdo da tarefa.

## Exemplo

Na mesma entrega, a conta A implementa exportação CSV no serviço e a conta B escreve a documentação de uso a partir de um contrato combinado. Se a conta B for revisar a implementação, inicie a revisão quando o PR estiver disponível e informe o SHA. Se as duas sessões usarem a mesma identidade GitHub, registre qual sessão revisou em comentário e faça a aprovação final você mesmo.

## Limites e evolução

O despacho entre as duas contas é manual. As sessões compartilham o estado pelo GitHub, com os próprios logins e limites. Para disparo automático, uma evolução é integrar uma fila com o Codex SDK ou uma API suportada, usando identidade de serviço e orçamento próprios. A cobrança da API é separada da assinatura ChatGPT.

- [Instruções por repositório com AGENTS.md](https://developers.openai.com/codex/guides/agents-md)
- [Skills do Codex](https://developers.openai.com/codex/skills)
- [Worktrees no Codex](https://developers.openai.com/codex/app/worktrees)
- [Fluxos de desenvolvimento com Codex](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)
- [Cobrança do ChatGPT e da API](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform)

## Projetos de longa duração

Leia o [plano de integração](docs/projetos-de-longa-duracao.md) para versionar decisões, retomar entregas entre sessões e transformar falhas em verificações.

## Despacho pelo GitHub

1. Abra uma issue **no repositório que o Codex vai editar**, com objetivo,
   escopo e critério de aceite. O autor precisa ser proprietário ou colaborador.
2. Adicione `codex:A`, `codex:B` ou `codex:C` se quiser escolher a credencial.
   O padrão é B. Um colaborador adiciona `codex:ready` por último.
3. O Actions registra a reserva e publica o resultado na issue. Se houver
   mudanças, revise o patch no artefato da execução e aplique em uma branch
   de revisão. O workflow deixa a publicação do PR e o merge com os Dots.
   Para tentar outra vez, abra uma nova issue vinculada.

A execução usa a revisão da branch padrão no evento. Para habilitar em outro
repositório, instale os dois workflows, crie as etiquetas e configure os
Secrets `OPENAI_API_KEY_A`, `OPENAI_API_KEY_B` e `OPENAI_API_KEY_C` conforme os
executores em uso. Os Secrets do Gênesis não são compartilhados com outros
repositórios. Para trabalho privado, use issues e artifacts no repo privado.

Os Dots podem consultar as issues em suas rondas, escolher o executor e revisar
as entregas. Registre dependências e pedidos de ajuda na issue central.
