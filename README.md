# lab-cfgserver-workflows

**Repo público con valores ficticios.** Es parte de un laboratorio personal; no contiene secretos ni datos reales.

## Qué es y para qué sirve

Aquí se escriben una sola vez los workflows de GitHub Actions que usan los demás repos del laboratorio del Config Server. Cada repo tiene un workflow corto que llama a estos con sus datos, como quien importa una función de un módulo común. Un arreglo se hace aquí y llega a todos con un PR de Renovate (std-github-actions R09).

Es público porque `lab-cfgserver-infra` es público, y GitHub no deja que un repo público llame workflows de un repo privado.

## Cómo está organizado

| Ruta | Qué es |
|---|---|
| `.github/workflows/terraform-validate.yml` | Reutilizable. Valida Terraform sin AWS: `fmt` y `validate`, `tflint` y `trivy config`, un job por herramienta |
| `.github/workflows/properties-validate.yml` | Reutilizable. Valida cada PR a un repo de propiedades: sintaxis, estructura y claves, secretos y origen, un job por verificación |
| `.github/workflows/terraform-deploy.yml` | Reutilizable. Despliega una capa de Terraform: `plan` con un rol de solo lectura, `apply` del mismo plan tras tu aprobación en el environment y, en `03-data`, `seed` con un rol propio |
| `.github/workflows/java-ci.yml` | Reutilizable. Compila y prueba un servicio Java dentro del build de Docker y deja la imagen como artefacto de un día |
| `.github/workflows/vuln-scan.yml` | Reutilizable. Escanea con Trivy la imagen que dejó `java-ci`: falla con CRITICAL que tienen parche, avisa las HIGH |
| `.github/workflows/secret-scan.yml` | Reutilizable. Busca secretos con gitleaks en todo el historial del repo |
| `.github/workflows/image-build.yml` | Reutilizable. Construye la imagen con SBOM y procedencia. Sin rol de push la descarta (antes de H1); con rol la publica en ECR con el SHA corto como tag |
| `.github/workflows/image-promote.yml` | Reutilizable. Agrega el tag de versión `vX.Y.Z` a la imagen ya probada en dev, sin reconstruirla (mismo digest) |
| `.github/workflows/sync-config.yml` | Reutilizable. Copia `config/` del servicio al repo de propiedades y abre el PR 2 con la GitHub App `lab-cfgserver-sync` |
| `.github/actions/report-error/` | Acción que explica en palabras simples por qué falló un job: publica una anotación con el código del catálogo de errores (`platform-runbooks`), qué revisar primero y el enlace a la ficha. `errores.yml` es la copia mínima del catálogo que lee, sin red ni token |
| `.github/workflows/report-error-test.yml` | Propio de este repo. Prueba `report-error` con tres jobs que fallan a propósito. Termina en rojo por diseño y no es un check obligatorio |
| `.github/workflows/catalogo-check.yml` | Propio de este repo. En cada PR compara `errores.yml` con el `catalogo.json` del último release de `platform-runbooks`, y revisa que todo código que usen los workflows esté en la copia. Lee el catálogo con un token de solo lectura de la GitHub App `platform-runbooks-reader` (environment `catalogo`). Un segundo job compara `terminologia/terminos.yml` con el del último release de `platform-baselines`, con la misma App |
| `.github/workflows/pr-terminology.yml` | Reutilizable. Falla si un término del [mapa de terminología](https://github.com/alftorr0/platform-baselines/blob/main/terminologia/terminos.yml) aparece en el cuerpo del PR y no está en la sección 13 ([R12 de `git-repo-structure`](https://github.com/alftorr0/platform-baselines/blob/main/git/git-repo-structure.md)). Corre en `opened`, `edited`, `synchronize` y `reopened`. Usa `scripts/pr_terminology.py` y la copia `terminologia/terminos.yml`, traídos del mismo commit del workflow |
| `.github/workflows/terminologia.yml` | Propio de este repo. Aplica `pr-terminology` a los PR de este repo |
| `scripts/validate_properties.py` | Lo usa `properties-validate`: revisa la estructura del repo de propiedades, la forma de las claves y que las carpetas de servicio solo cambien desde `sync/*` |
| `config/yamllint.yml` | Reglas de yamllint para los repos de propiedades |
| `.github/actionlint.yaml` | Ignora en actionlint `job.workflow_repository` y `job.workflow_sha`, que la versión 1.7.12 aún no conoce |
| `.github/workflows/workflows-lint.yml` | Propio de este repo. Revisa estos workflows con `actionlint` y `zizmor` en cada PR |
| `renovate/default.json` | Configuración común de Renovate que extienden los demás repos |
| `renovate.json` | Renovate de este mismo repo |

Pendientes de [T13](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/specs/tasks.md) y siguientes: `java-ci`, `image-build`, `image-promote`, `secret-scan`, `vuln-scan`, `sync-config`, y `terraform-deploy`.

## Cómo se construye y se prueba

No hay build. Cada PR corre `workflows-lint`. Para probar en tu máquina, con Docker Desktop activo:

```powershell
docker run --rm -v "${PWD}:/repo" -w /repo rhysd/actionlint:1.7.12
docker run --rm -v "${PWD}:/repo" -w /repo ghcr.io/zizmorcore/zizmor:1.33.1 --offline --min-severity high .github/workflows
```

## Configuración

| Workflow | Entrada | Para qué |
|---|---|---|
| `terraform-validate` | `directories` | Capas y módulos a validar, separados por espacios |
| `terraform-validate` | `tflint-config` | Ruta del `.tflint.hcl`; por defecto en la raíz |
| `properties-validate` | `services` | Carpetas de servicio permitidas, separadas por espacios |
| `properties-validate` | `profiles` | Perfiles con archivo propio; por defecto `dev prd local` |
| `terraform-deploy` | `layer`, `scenario` | Capa (`02-config-server`, `03-data`, `04-services`) y escenario (`pub`). Arman la llave del estado y eligen el tfvars |
| `terraform-deploy` | `plan-role`, `apply-role`, `seed-role` | ARN de los roles de OIDC de `01-platform` (`ghtfplan`, `ghtfapply`, `ghseed`). No son secretos |
| `terraform-deploy` | `environment` | Environment con revisores obligatorios; por defecto `dev`. Debe coincidir con la trust policy del rol de apply |
| `terraform-deploy` | `seed` | `none`, `after-apply` (solo si hubo apply) o `always` |
| `java-ci` | `service-name` | Nombre de la imagen y del artefacto. Devuelve `image-artifact` para `vuln-scan` |
| `vuln-scan` | `image-artifact` | Artefacto que dejó `java-ci` en la misma ejecución |
| `image-build` | `service-name`, `ecr-repository`, `aws-region`, `push-role` | `push-role` vacío: no publica. Devuelve `image-digest` e `image-tag` |
| `image-promote` | `service-name`, `ecr-repository`, `aws-region`, `promote-role` | Corre sobre un tag `vX.Y.Z`. `promote-role` vacío: solo informa qué imagen promovería |
| `sync-config` | `service-name`, `properties-repository`, `environment`; secret `SYNC_APP_PRIVATE_KEY` | El environment (por defecto `sync`) del repo llamador debe tener la variable `SYNC_APP_CLIENT_ID` y el secret `SYNC_APP_PRIVATE_KEY`, y el llamador pasa ese secret por nombre: `SYNC_APP_PRIVATE_KEY: ${{ secrets.SYNC_APP_PRIVATE_KEY }}`. Devuelve `pull-request` |

Las herramientas corren desde su imagen oficial fijada por versión y digest (R03). yamllint y PyYAML no tienen imagen oficial: van por versión exacta desde PyPI, excepción de `std-config-externalization` R16. Las acciones van fijadas por SHA (R02).

## Cómo se despliega

Se publica con un tag `vX.Y.Z` en `main`. Los repos llaman por el SHA de ese tag, nunca por rama:

```yaml
jobs:
  validar:
    permissions:
      contents: read
    uses: alftorr0/lab-cfgserver-workflows/.github/workflows/terraform-validate.yml@<sha> # v1.0.0
    with:
      directories: "01-platform modules/ecs-service"
```

Un cambio aquí no afecta a nadie hasta que Renovate sube el SHA en cada repo.

## Glosario

| Término | Qué es | En este repo | Desde Python |
|---|---|---|---|
| Workflow reutilizable | Workflow que otros repos llaman con `uses:` | `terraform-validate.yml` | Una función de un módulo común |
| Fijar por SHA | Llamar a una acción o workflow por su commit exacto | `actions/checkout@3d3c42e…` | `paquete==1.2.3 --hash=...` |
| Digest | Huella SHA-256 del contenido de una imagen | `aquasec/trivy:0.77.0@sha256:…` | El hash de un wheel |
| Preset de Renovate | Configuración que otros repos heredan | `renovate/default.json` | Una clase base |

## Cómo se contribuye

Ramas `feature/*` desde `develop`, PR hacia `develop` con squash, y de `develop` a `main` con merge commit y tag `vX.Y.Z` (std-git-repo-structure). Mensajes con Conventional Commits.

## Responsables

Alfonso Torres (`alftorr0`).

## Enlaces

- Laboratorio: README de `poc-config-server-ecs`.
- Estándares: `std-github-actions`, `std-git-repo-structure`.

## Referencias en el código

Los comentarios del código y de los workflows citan decisiones, tareas y pruebas del laboratorio por su id. Todas se abren en [lab-cfgserver-docs](https://github.com/alftorr0/lab-cfgserver-docs):

| Id | Dónde está |
|---|---|
| `ADR-013` | [Bitácora de decisiones](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/docs/decisiones/bitacora-decisiones-devops.md), ancla `#adr-013` |
| `T16` | [Tareas de la spec](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/specs/tasks.md) |
| `D17` | [Decisiones de diseño](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/specs/design.md#3-decisiones-de-diseño) |
| `E05`, `P10` | [Casos de prueba](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/docs/pruebas/README.md) |
| `R12`, `R19` | Reglas de los [estándares](https://github.com/alftorr0/platform-baselines) |
