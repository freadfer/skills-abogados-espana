---
name: auditar-citas
description: "Comprueba las citas de un escrito jurídico español o de la respuesta de una IA: normas, artículos, sentencias y plazos inventados, derogados o que no dicen lo que se afirma. Úsala antes de presentar o si preguntan «¿existe esta sentencia?»."
---

# auditar-citas

Comprueba que cada cita existe, está vigente y dice lo que el texto le atribuye.

## Flujo

1. Extrae cada cita: norma y artículo, o resolución con órgano, fecha, número, ECLI y ROJ, junto con la frase que apoya.
2. Ábrela en su fuente: BOE consolidado para normas, CENDOJ para sentencias, Tribunal Constitucional o Curia para las suyas. Un resumen o un comentario no basta.
3. Comprueba la redacción aplicable en la fecha del asunto, no solo la vigente hoy, y el régimen transitorio.
4. Compara con el texto: números, plazos, importes, negaciones («no», «salvo») y sujeto obligado.
5. En sentencias, distingue la razón de la decisión de lo que alega una parte, de un comentario de paso y de un voto particular.
6. Clasifica cada cita con un único veredicto y propone la corrección. No reescribas en silencio.

## Veredictos

| Veredicto | Cuándo |
|---|---|
| Correcta | La has abierto y apoya la afirmación |
| Imprecisa | Existe, pero el artículo, el apartado o el matiz no son exactos |
| No apoya | Existe, pero no dice eso |
| No vigente | Derogada o en otra redacción en la fecha relevante |
| No localizada | No aparece en la fuente oficial: no la uses |
| Sin comprobar | No has podido abrir la fuente |

«No localizada» y «sin comprobar» son distintas: no conviertas una en la otra.

## Salida

Una frase con el resultado, y esta tabla:

| Cita | Afirmación que apoya | Fuente y fecha de consulta | Veredicto | Corrección |
|---|---|---|---|---|

Termina con lo que debe revisar una persona antes de firmar.

## Fuentes

- [BOE, legislación consolidada](https://www.boe.es/buscar/legislacion.php). Tiene carácter informativo.
- [CENDOJ](https://www.poderjudicial.es/search/), [Tribunal Constitucional](https://hj.tribunalconstitucional.es/) y [Curia](https://curia.europa.eu/).

## Límites

No sustituye el criterio del abogado ni es asesoramiento jurídico. No uses datos reales de clientes
en herramientas no aprobadas. Si no puedes abrir una fuente, dilo; no la des por comprobada.
