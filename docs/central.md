# Central dos Dots e Codex

O Gênesis coordena entregas entre duas contas. A issue central descreve o resultado que você quer alcançar. Cada tarefa vinculada tem um responsável, uma entrega observável e as dependências para começar. Consulte [Projetos](../projects.md) para localizar o código.

## Escolha o ambiente pela tarefa

Um Dot pode assumir a entrega, navegar, usar aplicativos e executar código no computador disponível. Pode chamar o Codex da própria conta quando uma parte do trabalho se beneficia de uma sessão dedicada ao repositório. Antes de dividir a tarefa, confira em cada conta quais recursos estão disponíveis e se o agente consegue abrir o projeto ou a prévia. O uso do computador local exige habilitação própria para o Dot.

- [Primeiros passos com seu Dot](https://help.openai.com/pt-br/articles/20001530-getting-started-with-your-dot)
- [Navegador, rede e computador na nuvem](https://help.openai.com/pt-br/articles/20001554-managing-dots-in-chatgpt-workspaces)
- [Tarefas do Codex iniciadas por Dots](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/)

## Exemplo de entrega com quatro contribuições

Objetivo ilustrativo: permitir que uma pessoa baixe no navegador um CSV dos registros filtrados. Antes de dividir, combine os parâmetros de filtro, as colunas e o comportamento para uma lista vazia.

| Responsável | O que pode construir | Quem usa a entrega |
| --- | --- | --- |
| Dot A | Usar o app atual, criar dados fictícios com itens dentro e fora do filtro e escrever um CSV esperado à mão. | Codex A usa a amostra para testar o exportador. Dot B usa o resultado esperado para conferir o download. |
| Codex A | Implementar o exportador e testar a seleção de linhas, a ordem das colunas e o escape de caracteres. | Codex B integra a interface ao contrato combinado. |
| Codex B | Implementar o botão, enviar os filtros ativos e tratar sucesso e falha. Começar com uma resposta simulada enquanto o exportador fica pronto. | Dot B exercita o fluxo na prévia integrada. |
| Dot B | Escrever um script que compare o arquivo baixado com a amostra esperada. Quando a prévia estiver pronta, aplicar o filtro no navegador, baixar o CSV e rodar a comparação. | A equipe recebe um teste reutilizável e o resultado observado na versão integrada. |

Os papéis mudam conforme o projeto. Se o Dot tiver acesso ao repositório e puder concluir uma pequena correção com seu próprio computador, ele pode assumir o código, o teste e o PR. Abra outra frente quando houver uma entrega independente que possa avançar.

## Coordenação pelo GitHub

1. Abra a issue central e use o [modelo de tarefa](../.github/ISSUE_TEMPLATE/tarefa.md) para distribuir o trabalho. Cada frente registra o responsável, o que pode editar, a revisão base, a saída esperada e onde vai entregá-la.
2. Envie a cada Dot o link inicial da sua tarefa. Quem assumir uma implementação usa branch própria. Se uma dependência atrasar, registre o que falta e avance na parte independente.
3. Ao entregar, publique o link do artefato ou PR na issue, com a versão, o que foi verificado e quem já pode continuar. Para resultados no navegador, identifique a prévia e sua revisão, os passos, o esperado e o observado. Use o repositório privado do projeto para evidências privadas.
4. Quem integra testa as partes juntas. No exemplo, o aceite exige que o arquivo baixado da prévia integrada contenha os dados filtrados esperados. O responsável pelo projeto decide o merge.

O piloto usa uma mensagem inicial em cada conta. A issue compartilhada permite retomar o trabalho nas duas contas. O envio automático de tarefas de uma conta para outra ainda precisa de uma integração validada.

### Mensagem inicial para cada Dot

> Assuma a tarefa [link] da entrega [issue central]. O resultado esperado é [artefato ou comportamento]. Confira o que já existe e as dependências. Use seu navegador, computador, aplicativos conectados ou Codex conforme o trabalho pedir. Se abrir uma tarefa no Codex, delimite a parte dele e avance na sua. Registre o resultado verificável e indique quem pode continuar a partir dele.
