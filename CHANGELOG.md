# Changelog

Formato: [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/). Versiones: [SemVer](https://semver.org/spec/v2.0.0.html). Cada versión se publica con un tag `vX.Y.Z` en `main`, y los repos llaman a los workflows por el SHA de ese tag.

## [Sin publicar]

## [2.2.1] - 08/12/2026

### Corregido

- 08/12/2026: `pr-terminology` se omite en los PR que abre un bot (Renovate o la App de sincronización), que no usan la plantilla y no tienen sección 13. Sin esto, el check obligatorio bloquearía esos PR; un job omitido cuenta como aprobado. [#56](https://github.com/alftorr0/lab-cfgserver-workflows/pull/56).

## [2.2.0] - 09/12/2026

### Agregado

- 08/12/2026: workflow reutilizable `pr-terminology`, que falla si un término del mapa de terminología aparece en el cuerpo de un PR y no está en la sección 13, con su script `scripts/pr_terminology.py` y la copia del mapa `terminologia/terminos.yml`. `terminologia.yml` lo aplica a este repo, y `catalogo-check` suma un job que compara la copia con el último release de [platform-baselines](https://github.com/alftorr0/platform-baselines). [#53](https://github.com/alftorr0/lab-cfgserver-workflows/pull/53).

### Cambiado

- 09/12/2026: la plantilla de PR toma la estructura común de [platform-baselines](https://github.com/alftorr0/platform-baselines/blob/main/.github/pull_request_template.md): diagrama de secuencia con `autonumber` y su configuración de espacio, terminología en tres columnas apoyada en el mapa, roles en lugar de nombres, referencias con enlace y códigos del catálogo de errores en la sección 10. Las secciones 2, 9 y 12, propias de este repo, no cambian.

### Corregido

- 08/12/2026: `workflows-lint` acepta la etiqueta de runner `ubuntu-26.04`. GitHub ya la ofrece como imagen estable, pero actionlint 1.7.12 no la conoce y rechazaba el PR de Renovate que sube los workflows a esa imagen ([#31](https://github.com/alftorr0/lab-cfgserver-workflows/pull/31)).

## [2.1.0] - 08/12/2026

### Agregado

- 08/12/2026: los nueve workflows reutilizables explican sus fallas con `report-error`. Cada job termina con dos pasos que solo corren si falló: traen la acción del mismo commit del workflow y publican una anotación con el código del catálogo de errores y el enlace a su ficha. Códigos por paso: credenciales de AWS `ERR-OIDC-001`, gitleaks `ERR-SEC-001`, tflint y trivy `ERR-LINT-001`, huella aprobada que no se puede descargar `ERR-TF-002`. Cualquier otra falla sale como `ERR-GEN-000`.
- 08/12/2026: acción `report-error`. Cuando un job falla, publica una sola anotación con el código del catálogo de errores, su título y su resumen, y escribe en el resumen del job qué revisar primero y el enlace a la ficha de `platform-runbooks`. Resuelve el código en este orden: el que dejó el paso en `ERR_CODE`, el mapa `step-codes` o `ERR-GEN-000`. No lee el catálogo durante la corrida: usa su copia `errores.yml`.
- 08/12/2026: check `catalogo-check` en los PR de este repo. Falla si `errores.yml` tiene un código que no existe o no está vigente en el catálogo de `platform-runbooks`, si su título, resumen o pasos difieren, o si un workflow usa un código que no está en la copia.

### Cambiado

- 08/12/2026: en `terraform-deploy`, la comparación con el plan aprobado deja su propio código: `ERR-TF-002` si falta `approved-run-id` o la corrida es de otro commit, y `ERR-TF-001` si el plan cambió. Ya no publica su propia anotación: la publica `report-error`, para que haya una sola por falla. El detalle sigue en el log del paso.

## [2.0.0] - 08/12/2026

### Cambiado (incompatible)

- 08/12/2026: `terraform-deploy` ya no depende de los revisores obligatorios del environment, que en un repo privado con GitHub Pro no existen. Entradas nuevas `mode` (`plan` por defecto) y `approved-run-id`. Con `mode=plan` calcula el plan y publica su huella (los `resource_changes`, siete días). Con `mode=apply`, lanzado a mano, vuelve a planificar y aplica solo si la huella y el commit coinciden con la corrida aprobada. Quien llamaba con los valores por defecto ahora solo planifica: debe lanzar el apply.

## [1.9.0] - 08/12/2026

### Cambiado

- 08/12/2026: `image-build` e `image-promote` corren en el environment `ecr-push` del repo que llama (entrada `environment`). El rol de OIDC de ECR pasa a confiar en ese environment y no en la rama: la regla del environment (rama `develop`, tags `v*`) decide desde dónde se publica. Los repos que llaman deben tener el environment creado.
- 06/12/2026: las descripciones de `sync-config` y `terraform-deploy` ya no mencionan el escenario `priv`, retirado en el laboratorio ([ADR-024](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/docs/decisiones/bitacora-decisiones-devops.md#adr-024)). Sin cambio de comportamiento.

## [1.8.0] - 06/12/2026

### Agregado

- 06/12/2026: `java-ci` pasa `JAVADOC_STRICT=true` al build en los PR hacia `main`, para que doclint haga fallar el CI con Javadoc mal formado; en los demás casos solo advierte (std-code-documentation R07b). Un Dockerfile que no declara ese `ARG` lo ignora.

## [1.7.0] - 06/12/2026

### Corregido

- 06/12/2026: `sync-config` recibía vacía la llave de la App: un workflow reutilizable solo ve los secrets que el llamador le pasa, aunque declare el environment. Ahora declara el secret `SYNC_APP_PRIVATE_KEY` y el llamador lo pasa por nombre. **Cambio para los llamadores:** agregar `secrets: SYNC_APP_PRIVATE_KEY: ${{ secrets.SYNC_APP_PRIVATE_KEY }}`.

## [1.6.1] - 06/12/2026

### Corregido

- 06/12/2026: el job `tflint` de `terraform-validate` fallaba con 403 por el límite de la API de GitHub (60 consultas por hora por IP, compartido en los runners). Ahora `tflint --init` usa el `GITHUB_TOKEN` del job, de solo lectura, como recomienda la documentación de tflint.

## [1.6.0] - 06/12/2026

### Agregado

- 05/12/2026: `sync-config`. Copia `config/` del servicio a su carpeta en el repo de propiedades (copia exacta, con borrados), crea la rama `sync/<servicio>-<sha>` y abre el PR 2 hacia `main`, con un token temporal de la GitHub App `lab-cfgserver-sync` limitado a ese repo. Sin cambios, no abre PR ([T13](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/specs/tasks.md)).

## [1.5.0] - 05/12/2026

### Agregado

- 05/12/2026: `image-promote`. Al publicar el tag `vX.Y.Z` en el merge de develop a main, agrega ese tag a la imagen que `image-build` dejó con el SHA corto del último commit de develop, copiando el manifiesto: mismo digest, sin reconstruir. Sin `promote-role` (antes de H1) solo informa ([T13](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/specs/tasks.md)).

## [1.4.0] - 05/12/2026

### Agregado

- 05/12/2026: `image-build`. Construye la imagen con `buildx`, SBOM y procedencia, con BuildKit y el generador del SBOM fijados por digest. Sin `push-role` (antes de H1) construye y descarta; con `push-role` entra por OIDC y publica en ECR con el SHA corto como tag ([T13](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/specs/tasks.md)).

## [1.3.0] - 05/12/2026

### Agregado

- 05/12/2026: `java-ci` (build de Docker con las pruebas dentro y la imagen como artefacto de un día), `vuln-scan` (Trivy sobre esa imagen: falla con CRITICAL con parche) y `secret-scan` (gitleaks sobre todo el historial). Un job por herramienta ([T13](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/specs/tasks.md)).

## [1.2.1] - 05/12/2026

### Corregido

- 05/12/2026: `validate_properties.py` rechazaba toda clave con prefijo `aws.`, incluidas las del global que sí son del repo de propiedades (`aws.client.max-retries`, `aws.client.api-timeout-ms`, `aws.endpoint-override`, `aws.s3.path-style`). Ahora solo reserva `aws.region`, como dice std-config-externalization R04.

## [1.2.0] - 05/12/2026

### Agregado

- 05/12/2026: `terraform-deploy` con tres jobs: `plan` (rol de solo lectura, resumen en la ejecución y plan como artefacto de un día), `apply` del mismo plan tras la aprobación en el environment y `seed` de los datos de ejemplo con un rol propio ([T13](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/specs/tasks.md)).

## [1.1.0] - 05/12/2026

### Agregado

- 05/12/2026: `properties-validate` con cuatro jobs: sintaxis (yamllint), estructura y claves (`scripts/validate_properties.py`), secretos (gitleaks y `{cipher}`) y origen de los cambios en carpetas de servicio (solo desde `sync/*`). Configuración de yamllint en `config/yamllint.yml` ([T13](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/specs/tasks.md)).

## [1.0.0] - 05/12/2026

### Agregado

- 03/12/2026: `terraform-validate` (jobs `terraform`, `tflint` y `trivy`), `workflows-lint` (actionlint y zizmor sobre este repo) y la configuración común de Renovate en `renovate/default.json` ([T13](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/specs/tasks.md)).
