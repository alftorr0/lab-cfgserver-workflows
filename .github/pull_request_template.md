## Qué cambia

<!-- En lenguaje natural: qué workflow y qué comportamiento. -->

## Por qué

## Cómo se probó

- [ ] `actionlint` y `zizmor` sin hallazgos (job `workflows-lint`)
- [ ] Probado desde un repo que lo llama, o explicado por qué no aplica

## Riesgo y cómo se revierte

<!-- Los repos llaman por SHA: un cambio aquí no los afecta hasta que suban de versión. -->

## Lista de verificación

- [ ] Acciones fijadas por SHA e imágenes por digest
- [ ] `permissions` mínimos por job
- [ ] README y CHANGELOG al día; tag `vX.Y.Z` al integrar en `main`
