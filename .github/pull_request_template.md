<!--
Cómo escribir este PR (std-git-repo-structure R12):
- Escribe para alguien de negocio, producto o soporte. Si no lo entendería sin pedir contexto, reescribe.
- La primera vez que uses un término técnico o un código interno (pipeline, [P13](https://github.com/alftorr0/lab-cfgserver-docs/blob/main/docs/pruebas/casos/P13-skill-microservice-compliance.md), R12), explícalo en pocas palabras y agrégalo a Terminología.
- Primero el beneficio para el equipo o el negocio; al final, el hallazgo, la regla o el ticket que cierra.
- Frases completas, con conectores. Nada de telegramas ni de listas de comandos en las primeras secciones.
- Nada abstracto: si dices "acción manual" o "control humano", di quién hace qué, dónde y en qué momento.
- Ninguna sección se omite. Si no aplica, escribe "Sin impacto" o "No aplica", según lo que cuentes, y una línea con el porqué. En la lista de verificación, cada punto que no aplica lleva su porqué.
-->

## 1. Resumen

<!-- El resumen de 30 segundos: qué pasa y para qué, en lenguaje cotidiano. Sin rutas, comandos ni códigos. Si ayuda, una analogía. -->

## 2. Control de cambios

<!-- Lo concreto: qué automatización cambia y cómo se comporta distinto. Nombra las cosas por lo que son antes que por su archivo. -->

<!-- Si el cambio toca componentes (capas, servicios, recursos), explica qué hay en cada uno y qué servicios de la nube usa.
     Si cambia lo que una persona debe hacer, escribe "Qué tendrás que hacer": los pasos, dónde y en qué orden. -->

## 3. Secuencia de ejecución

<!-- Cómo ocurre el flujo que este cambio crea o modifica, paso a paso: quién actúa, sobre qué y en qué orden.
     Usa un diagrama mermaid (sequenceDiagram) y, debajo, una explicación en palabras de cada paso y de cada bifurcación (alt / else).
     Si el cambio no crea ni modifica ningún flujo, escribe "No aplica" y el porqué. -->

## 4. Valor que aporta

<!-- El problema real que resuelve y cómo ayuda al equipo o al negocio. Al final, la referencia: hallazgo, regla o ticket. -->

## 5. Riesgos que mitiga

<!-- Qué riesgo que ya existe reduce o elimina este cambio: operativo, de seguridad, de costo o de cumplimiento. -->

## 6. Impacto en FinOps (costos)

<!-- ¿El costo sube, baja o no cambia? Si cambia: qué recurso lo genera y una estimación en USD por mes. -->

## 7. Impacto en SecOps (seguridad)

<!-- Permisos, secretos, exposición a internet y datos sensibles: qué cambia y por qué sigue siendo seguro. -->

## 8. Impacto en SysOps (gobierno, operación y monitoreo)

<!-- Gobierno: estándares, tags y aprobaciones. Operación: despliegue, dependencias y pasos manuales. Monitoreo: logs, métricas y alertas. -->

## 9. Evidencia de validación

<!-- Qué se comprobó y con qué resultado, con el enlace a la corrida o la captura.
     Las casillas las marca quien abre el PR, antes de pedir la revisión: [x] es comprobado, o no aplica con su porqué.
     Una casilla vacía es una prueba pendiente: di por qué no se hizo y cuándo se hará. Solo se integra con una casilla vacía si la prueba es posterior al merge y está declarada. -->

- [ ] `actionlint` y `zizmor` sin hallazgos (job `workflows-lint`)
- [ ] Probado desde un repo que lo llama, o explicado por qué no aplica

## 10. Troubleshooting y rollback

<!-- Qué podría fallar, cómo se nota, qué revisar primero y cómo se vuelve atrás. Los repos llaman por SHA: un cambio aquí no los afecta hasta que suban de versión. -->

## 11. Detalle técnico

<!-- Opcional, al final: rutas, ids, comandos, salidas y configuración. Para quien revisa a fondo. -->

## 12. Lista de verificación

- [ ] Acciones fijadas por SHA e imágenes por digest
- [ ] `permissions` mínimos por job
- [ ] README y CHANGELOG al día; tag `vX.Y.Z` al integrar en `main`

## 13. Terminología

<!-- Todo término técnico, sigla, archivo, parámetro, versión o permiso que aparezca en cualquier sección, incluido el Detalle técnico, explicado en una línea y en lenguaje natural: qué es y para qué sirve en este PR.
     Ejemplo: "actions: read: permiso para leer otras corridas de este repositorio; aquí, para descargar la huella del plan revisado". -->

| Término | Qué significa en este PR |
|---|---|
| | |
