#!/usr/bin/env bash
set -euo pipefail

cd "$(git rev-parse --show-toplevel)"
git diff --check HEAD

for arquivo in README.md AGENTS.md projects.md docs/central.md \
  docs/projetos-de-longa-duracao.md .github/ISSUE_TEMPLATE/tarefa.md \
  .github/pull_request_template.md .agents/skills/genesis-handoff/SKILL.md; do
  test -s "$arquivo" || { echo "Arquivo ausente ou vazio: $arquivo" >&2; exit 1; }
done

grep -Fq '](docs/central.md#piloto-em-andamento)' README.md
grep -Fxq '## Piloto em andamento' docs/central.md
for issue in 2 3 4 5 6; do
  grep -Fq "](https://github.com/Sllay/Genesis/issues/$issue)" docs/central.md
done

printf 'OK: caminho do README e referências do piloto na revisão %s\n' "$(git rev-parse HEAD)"
