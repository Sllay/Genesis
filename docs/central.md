# Central dos Dots e Codex

O Gênesis reúne as issues, os PRs e os repasses das duas contas. Use [Projetos](../projects.md) para localizar repositórios.

## Como os dois Dots trabalham

| Participante | Responsabilidade |
| --- | --- |
| Dot da Conta A | Entender a tarefa A, preparar a abordagem, iniciar e acompanhar o trabalho no Codex A e registrar a entrega. |
| Dot da Conta B | Entender a tarefa B, preparar a abordagem, iniciar e acompanhar o trabalho no Codex B e registrar a entrega. |
| Codex de cada conta | Trabalhar no repositório, implementar a sua parte, rodar os testes e preparar o PR com o SHA testado. |

Os Dots podem assumir tarefas de desenvolvimento do começo ao fim, inclusive escrever propostas de código e pedir ao Codex para aplicar, testar e ajustar mudanças no repositório. Cada Dot trabalha com as permissões da própria conta. O GitHub guarda as decisões, os resultados e o ponto de retomada. No Gênesis público, registre apenas conteúdo adequado para publicação.

- [Dots no ChatGPT](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)
- [Acesso e permissões dos Dots](https://help.openai.com/pt-br/articles/20001529-dots-privacy-security-and-safety-faqs)

## Piloto de implementação em paralelo

1. Confirme nas duas contas o acesso ao repositório pelo Codex e a capacidade de preparar PRs.
2. Abra uma issue central e duas issues de execução com o [modelo de tarefa](../.github/ISSUE_TEMPLATE/tarefa.md). Registre o SHA base comum, os arquivos de cada tarefa, o contrato entre as partes e os critérios de aceite.
3. Envie o prompt abaixo aos dois Dots, com o link da issue de cada um. Por exemplo, a Conta A implementa uma função de exportação CSV e a Conta B implementa o comando que chama a função. Combine antes a assinatura da função, o formato da saída e o tratamento de erros.
4. Cada conta abre seu PR em uma branch própria e registra na issue central o link, o SHA testado, os resultados e as pendências. Se uma tarefa depender do código da outra, registre essa dependência e combine a ordem de integração. Se ambas precisarem editar o mesmo arquivo, alinhe a divisão ou trabalhe em sequência.
5. Rode os testes de integração com as duas partes juntas e registre o resultado na issue central. As contas podem revisar os PRs uma da outra usando o SHA entregue. O responsável pelo projeto decide o merge.

### Prompt para enviar a cada Dot

> Você é responsável pela issue [link] no repositório [owner/repo], a partir do commit [SHA base]. Leia a issue central [link] e confirme os arquivos da sua tarefa e o contrato com a outra conta. Prepare a abordagem e inicie uma tarefa no Codex da sua conta para implementar, testar e preparar um PR em uma branch própria. Acompanhe os resultados, trate os bloqueios da sua parte e registre na issue central o PR, o SHA testado, os testes e o que a outra conta precisa saber.

O piloto começa com uma mensagem sua para cada Dot. Para uma entrega em sequência ou uma revisão específica, passe à outra conta a issue, o PR e o SHA que ela deve usar.
