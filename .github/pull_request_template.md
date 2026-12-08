## En simple

<!-- Para alguien sin contexto: qué pasa y para qué, en dos o tres líneas y sin jerga. Si ayuda, una analogía. -->

## Qué cambia

<!-- Lo concreto: qué workflow y qué comportamiento. -->

## Qué se gana o qué riesgo cubre

<!-- El valor del cambio: qué problema resuelve o qué evita. -->

## Cómo se probó

- [ ] `actionlint` y `zizmor` sin hallazgos (job `workflows-lint`)
- [ ] Probado desde un repo que lo llama, o explicado por qué no aplica

## Riesgo y cómo se revierte

<!-- Los repos llaman por SHA: un cambio aquí no los afecta hasta que suban de versión. -->

## Detalle técnico

<!-- Opcional, al final: ids, comandos, salidas, configuración. Para quien revisa a fondo. -->

## Lista de verificación

- [ ] Acciones fijadas por SHA e imágenes por digest
- [ ] `permissions` mínimos por job
- [ ] README y CHANGELOG al día; tag `vX.Y.Z` al integrar en `main`
