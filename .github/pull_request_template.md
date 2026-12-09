<!--
Cómo escribir este PR (git-repo-structure R12):
- Escribe para alguien de negocio, producto o soporte. Si no lo entendería sin pedir contexto, reescribe.
- La primera vez que uses un término técnico o un código interno (pipeline, P13, R12), explícalo en pocas palabras y agrégalo a Terminología.
- Primero el beneficio para el equipo o el negocio; al final, el hallazgo, la regla o el ticket que cierra.
- Frases completas, con conectores. Nada de telegramas ni de listas de comandos en las primeras secciones.
- Nada abstracto: si dices "acción manual" o "control humano", di quién hace qué, dónde y en qué momento.
- Las personas se nombran por su rol (responsable del repo, autor del PR, revisor), nunca por su nombre: el repo es transversal. Las herramientas sí se nombran (GitHub, Terraform, Claude).
- Toda referencia (PR, regla, decisión, prueba) lleva su enlace. Un id que solo existe en un documento local no se escribe: enlaza el PR o el documento publicado. Las fuentes externas van al final, en "Referencias" (git-repo-structure R19).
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
     Si el cambio no crea ni modifica ningún flujo, borra el diagrama y escribe "No aplica" y el porqué.
     Reglas del diagrama (git-repo-structure R12):
     - Conserva el bloque %%{init}%% tal como está: da el espacio para leerlo con el zoom de GitHub. No subas boxTextMargin.
     - Cada título de alt / else en una sola línea, escrito como condición: "Si ...".
     - Dentro de un alt, solo mensajes entre actores distintos, nunca de un actor a sí mismo.
     - Cada etiqueta empieza con &nbsp;<br/> para quedar al ras de su flecha.
     - Después de cada flecha dentro de una rama, y de la flecha que antecede a una rama, un espaciador: Note over A,B: &nbsp;
     - Dibújalo localmente antes de publicar.
     Debajo, una lista numerada: un punto por cada número del diagrama, en el mismo orden y en lenguaje natural. -->

```mermaid
%%{init: {"theme": "dark", "themeVariables": {"noteBkgColor": "transparent", "noteBorderColor": "transparent"}, "sequence": {"wrap": false, "diagramMarginX": 120, "diagramMarginY": 50, "actorMargin": 360, "width": 240, "height": 70, "boxMargin": 10, "boxTextMargin": 5, "noteMargin": 10, "messageMargin": 40}}}%%
sequenceDiagram
  autonumber
  participant A as Actor que inicia
  participant B as Actor que responde
  A->>B: &nbsp;<br/>Qué pide
  B->>A: &nbsp;<br/>Qué entrega
  Note over A,B: &nbsp;
  alt Si se cumple la condición
    A->>B: &nbsp;<br/>Qué pasa en ese caso
    Note over A,B: &nbsp;
  else Si no se cumple
    A->>B: &nbsp;<br/>Qué pasa en el otro caso
    Note over A,B: &nbsp;
  end
```

1. **Paso 1.** Qué pasa, en lenguaje natural.
2. **Paso 2.** ...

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

<!-- Qué podría fallar, cómo se nota, qué revisar primero y cómo se vuelve atrás.
     Cita los códigos del catálogo de errores que el cambio puede producir (por ejemplo ERR-OIDC-001), o "No aplica" y el porqué. -->

## 11. Detalle técnico

<!-- Opcional, al final: rutas, ids, comandos, salidas y configuración. Para quien revisa a fondo. -->

## 12. Lista de verificación

- [ ] Acciones fijadas por SHA e imágenes por digest
- [ ] `permissions` mínimos por job
- [ ] README y CHANGELOG al día; tag `vX.Y.Z` al integrar en `main`

## 13. Terminología

<!-- Todo término técnico, sigla, archivo, parámetro, versión o permiso que aparezca en cualquier sección, incluido el Detalle técnico, explicado en una línea y en lenguaje natural.
     Parte de las definiciones del mapa de terminología (terminologia/terminos.yml). Si un término no está en el mapa, súmalo al mapa en otro PR.
     Ejemplo: "actions: read: permiso para leer otras corridas de este repositorio; aquí, para descargar la huella del plan revisado". -->

| Término | Qué es | En este PR |
|---|---|---|
| | | |
