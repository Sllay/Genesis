# Codex no chat: um projeto, um chat por conta

A rota oficial deste projeto é usar o **Codex da conta autorizada** pelo próprio chat. API por chave e despacho GitHub Actions estão **temporariamente pausados**. Não tente outra conta, credenciais emprestadas, API, CLI ou gastos extras como substituto.

**Modelo e esforço:** para a Amora, use Sol como padrão quando a própria sessão oferecer essa opção, e esforço médio no Codex. Astral não é o padrão. Se a sessão não disponibilizar o modelo ou o nível solicitado, registre a limitação em vez de mudar silenciosamente.

## Antes de executar

1. Confira a issue, o repositório, a revisão base, o escopo e o aceite. Se a tarefa é do Dot, não a declare como execução do Codex até ter evidência.
2. Na própria conta, procure o chat dedicado do projeto pelo nome (ex.: **Amora · Codex**). Verifique que o repositório e a conta são os corretos e que o chat **aceita nova mensagem**. Guarde o vínculo na própria conta ou no espaço privado autorizado; só publique nome genérico e links para issues/PRs.
3. Se já existir, continue naquele chat com a nova issue e o SHA. Se houver outra tarefa em execução, aguarde ou coordene a sequência: não crie um chat paralelo só para evitar a fila. Trabalhos paralelos em contas distintas usam seus próprios chats e branches/worktrees; não compartilham credenciais.
4. Se não existir e houver tarefa autorizada para iniciar, abra **um** chat de Codex dedicado na conta correta e nomeie `<Projeto> · Codex`. No ChatGPT web ou desktop, abra uma conversa e selecione **Work in → Cloud**; no celular, abra **Codex → Cloud**. Escolha o ambiente publicado do projeto. Se ainda precisar publicar o ambiente, use web/desktop, conecte o repositório ao ambiente e verifique o acesso com uma tarefa autorizada. Depois retome a conversa original, inclusive no celular. Veja [Codex Cloud](https://help.openai.com/en/articles/20001545-using-codex-cloud) e [ambientes](https://learn.chatgpt.com/docs/environments/cloud-environments).
   - **Pelo próprio Dot, sem navegador:** se a sessão oferecer acesso a um ambiente Codex já configurado para a conta e o projeto, selecione-o para a primeira tarefa e confirme se o destino aparece como Codex e pode receber novas mensagens. A cada chamada seguinte use a opção de continuar no mesmo chat. A [documentação dos Dots](https://learn.chatgpt.com/docs/dots/tasks-and-memory) descreve essa rota e a opção de continuar chats Codex locais em computador conectado.
   - Se a sessão só listar um ambiente genérico e devolver uma conversa como **Dot/Work**, ela não confirma um chat do produto Codex. Um piloto de nuvem pode comprovar os seus próprios testes, mas não comprova despacho no Codex nem identidade ChatGPT distinta. Não faça desse piloto o chat oficial do Codex.
5. Se não houver opção, se um chat conhecido não abrir/aceitar nova mensagem, ou se não for possível confirmar a conta, registre **a etapa bloqueada** na issue. Não faça login em conta alheia nem abra cópia silenciosa; peça ao titular para abrir ou habilitar o chat certo na própria conta. Um chat do projeto só é substituído após o titular autorizar e o vínculo antigo ser marcado como substituído.

## Mensagem para continuar o chat

> Continue o trabalho do projeto [nome]: issue [link], repositório [owner/repo], base [branch e SHA]. Leia o AGENTS.md do repositório. O escopo é [escopo], o aceite é [critérios]. Não mexa fora desse recorte. Use branch/worktree exclusiva quando houver alteração. Relate revisão, comandos executados, resultados, pendências e próximo passo; não faça merge ou deploy por conta desta mensagem.

Depois, verifique o resultado e publique o resumo na issue. Registre separadamente **Codex confirmado**, **tarefa de nuvem do Dot** ou **não conseguiu despachar**. A distinção importa para pilotos em contas diferentes. O titular e seu Dot podem usar o mesmo chat quando a superfície oferece acesso aos dois; o GitHub continua sendo o ponto de repasse entre contas.

## Quando a cota do Codex acabar

1. Só acione este fluxo se o Codex sinalizar limite de uso. Registre a tarefa pendente, a conta afetada (sem e-mail, IDs ou credenciais) e a hora do primeiro bloqueio confirmado.
2. Programe **um retorno em 5 horas e 10 minutos**, contado do bloqueio, para essa conta e tarefa. Se o produto informar uma liberação posterior, respeite esse horário. Não crie timer preventivo, nem reinicie a contagem por olhar a fila. Erros de login, permissão ou rede são bloqueios diferentes.
3. Enquanto espera, avance no que não depende do Codex e não consome a cota bloqueada. Não mude de conta ou modelo para contornar o limite, não ligue API por chave e não crie outro chat.
4. Quando o timer tocar, verifique a disponibilidade e retome a tarefa no **mesmo chat do projeto**, no mesmo escopo. Os 5h10 são o nosso intervalo de tentativa, não garantia de liberação. Se continuar limitado, anote o novo erro e siga a próxima janela informada; se não houver, reprograme uma única checagem em 5h10 a partir da nova recusa, sem disparos repetidos. Pare se a tarefa já tiver sido concluída, cancelada ou substituída.
