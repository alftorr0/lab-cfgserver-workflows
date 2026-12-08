<!--
Cómo escribir este PR (std-git-repo-structure R12):
- Escribe para alguien de negocio, producto o soporte. Si no lo entendería sin pedir contexto, reescribe.
- La primera vez que uses un término técnico o un código interno (pipeline, P13, R12), explícalo en pocas palabras y agrégalo a Terminología.
- Primero el beneficio para el equipo o el negocio; al final, el hallazgo, la regla o el ticket que cierra.
- Frases completas, con conectores. Nada de telegramas ni de listas de comandos en las primeras secciones.
- Ninguna sección se omite. Si no aplica, escribe "Sin impacto" o "No aplica", según lo que cuentes, y una línea con el porqué. En la lista de verificación, cada punto que no aplica lleva su porqué.
-->

## 1. Resumen

<!-- El resumen de 30 segundos: qué pasa y para qué, en lenguaje cotidiano. Sin rutas, comandos ni códigos. Si ayuda, una analogía. -->

## 2. Control de cambios

<!-- Lo concreto: qué automatización cambia y cómo se comporta distinto. Nombra las cosas por lo que son antes que por su archivo. -->

## 3. Valor que aporta

<!-- El problema real que resuelve y cómo ayuda al equipo o al negocio. Al final, la referencia: hallazgo, regla o ticket. -->

## 4. Riesgos que mitiga

<!-- Qué riesgo que ya existe reduce o elimina este cambio: operativo, de seguridad, de costo o de cumplimiento. -->

## 5. Impacto en FinOps (costos)

<!-- ¿El costo sube, baja o no cambia? Si cambia: qué recurso lo genera y una estimación en USD por mes. -->

## 6. Impacto en SecOps (seguridad)

<!-- Permisos, secretos, exposición a internet y datos sensibles: qué cambia y por qué sigue siendo seguro. -->

## 7. Impacto en SysOps (gobierno, operación y monitoreo)

<!-- Gobierno: estándares, tags y aprobaciones. Operación: despliegue, dependencias y pasos manuales. Monitoreo: logs, métricas y alertas. -->

## 8. Evidencia de validación

<!-- Qué se comprobó y con qué resultado, con el enlace a la corrida o la captura. Marca lo que aplica. -->

- [ ] `actionlint` y `zizmor` sin hallazgos (job `workflows-lint`)
- [ ] Probado desde un repo que lo llama, o explicado por qué no aplica

## 9. Troubleshooting y rollback

<!-- Qué podría fallar, cómo se nota, qué revisar primero y cómo se vuelve atrás. Los repos llaman por SHA: un cambio aquí no los afecta hasta que suban de versión. -->

## 10. Detalle técnico

<!-- Opcional, al final: rutas, ids, comandos, salidas y configuración. Para quien revisa a fondo. -->

## 11. Lista de verificación

- [ ] Acciones fijadas por SHA e imágenes por digest
- [ ] `permissions` mínimos por job
- [ ] README y CHANGELOG al día; tag `vX.Y.Z` al integrar en `main`

## 12. Terminología

<!-- Cada término técnico o sigla que aparece en este PR, explicado en una línea y en lenguaje natural: qué es y para qué sirve aquí. Ejemplo: "Environment: una zona de GitHub con reglas propias; aquí define desde qué rama se puede publicar". -->

| Término | Qué significa en este PR |
|---|---|
| | |
