# lab-cfgserver-workflows

**Repo público con valores ficticios.** Es parte de un laboratorio personal; no contiene secretos ni datos reales.

## Qué es y para qué sirve

Aquí se escriben una sola vez los workflows de GitHub Actions que usan los demás repos del laboratorio del Config Server. Cada repo tiene un workflow corto que llama a estos con sus datos, como quien importa una función de un módulo común. Un arreglo se hace aquí y llega a todos con un PR de Renovate (std-github-actions R09).

Es público porque `lab-cfgserver-infra` es público, y GitHub no deja que un repo público llame workflows de un repo privado.

## Cómo está organizado

| Ruta | Qué es |
|---|---|
| `.github/workflows/terraform-validate.yml` | Reutilizable. Valida Terraform sin AWS: `fmt` y `validate`, `tflint` y `trivy config`, un job por herramienta |
| `.github/workflows/workflows-lint.yml` | Propio de este repo. Revisa estos workflows con `actionlint` y `zizmor` en cada PR |
| `renovate/default.json` | Configuración común de Renovate que extienden los demás repos |
| `renovate.json` | Renovate de este mismo repo |

Pendientes de T13 y siguientes: `java-ci`, `image-build`, `image-promote`, `secret-scan`, `vuln-scan`, `sync-config`, `terraform-deploy` y `properties-validate`.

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

Las herramientas corren desde su imagen oficial fijada por versión y digest (R03). Las acciones van fijadas por SHA (R02).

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
