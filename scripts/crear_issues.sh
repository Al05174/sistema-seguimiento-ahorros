#!/usr/bin/env bash
set -euo pipefail

gh label create requerimiento --color 0E8A16 --description "Requerimiento del proyecto" --force
gh label create usuarios --color 1D76DB --description "Modulo de usuarios" --force
gh label create metas --color 5319E7 --description "Modulo de metas de ahorro" --force
gh label create aportes --color FBCA04 --description "Modulo de aportes" --force
gh label create retiros --color D93F0B --description "Modulo de retiros" --force

gh issue create \
  --title "Crear modulo de usuarios" \
  --label "requerimiento,usuarios" \
  --body-file ".github/ISSUE_TEMPLATE/01-usuarios.md"

gh issue create \
  --title "Crear modulo de metas de ahorro" \
  --label "requerimiento,metas" \
  --body-file ".github/ISSUE_TEMPLATE/02-metas-ahorro.md"

gh issue create \
  --title "Registrar aportes a una meta" \
  --label "requerimiento,aportes" \
  --body-file ".github/ISSUE_TEMPLATE/03-aportes.md"

gh issue create \
  --title "Registrar retiros y actualizar balance" \
  --label "requerimiento,retiros" \
  --body-file ".github/ISSUE_TEMPLATE/04-retiros.md"
