<!--
Cómo escribir este PR (std-git-repo-structure R12):
- Escribe para alguien de negocio, producto o soporte. Si no lo entendería sin pedir contexto, reescribe.
- La primera vez que uses un término técnico o un código interno (pipeline, P13, R12), explícalo en pocas palabras o llévalo a Detalle técnico.
- Primero el beneficio para el equipo o el negocio; al final, el hallazgo, la regla o el ticket que cierra.
- Frases completas, con conectores. Nada de telegramas ni de listas de comandos en las primeras secciones.
-->

## En simple

<!-- El resumen de 30 segundos: qué pasa y para qué, en lenguaje cotidiano. Sin rutas, comandos ni códigos. Si ayuda, una analogía. -->

## Qué cambia

<!-- Lo concreto: qué automatización cambia y cómo se comporta distinto. Nombra las cosas por lo que son antes que por su archivo. -->

## Qué se gana o qué riesgo cubre

<!-- Primero el problema real que resuelve o el riesgo que evita, y cómo ayuda al equipo. Al final, la referencia: hallazgo, regla o ticket. -->

## Cómo se probó

<!-- Qué se comprobó y con qué resultado, contado en frases. Marca lo que aplica. -->

- [ ] `actionlint` y `zizmor` sin hallazgos (job `workflows-lint`)
- [ ] Probado desde un repo que lo llama, o explicado por qué no aplica

## Riesgo y cómo se revierte

<!-- Qué podría salir mal, a quién afectaría y cómo se vuelve atrás. Si el cambio no toca la ejecución, dilo con naturalidad. Los repos llaman por SHA: un cambio aquí no los afecta hasta que suban de versión. -->

## Detalle técnico

<!-- Opcional, al final: rutas, ids, comandos, salidas y configuración. Para quien revisa a fondo. -->

## Lista de verificación

- [ ] Acciones fijadas por SHA e imágenes por digest
- [ ] `permissions` mínimos por job
- [ ] README y CHANGELOG al día; tag `vX.Y.Z` al integrar en `main`
