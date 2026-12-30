# Open Skills for Lawyers in Spain

[![Tests](https://github.com/freadfer/skills-abogados-espana/actions/workflows/tests.yml/badge.svg)](https://github.com/freadfer/skills-abogados-espana/actions/workflows/tests.yml)

Instrucciones listas para que una IA trabaje como lo haría un abogado cuidadoso: abre la fuente
oficial, cita el artículo, dice lo que falta y deja la decisión a quien firma.

| Skill | Pídele, por ejemplo |
|---|---|
| [`auditar-citas`](skills/auditar-citas/SKILL.md) | «Comprueba las citas de este recurso» |
| [`masc-lo-1-2025`](skills/masc-lo-1-2025/SKILL.md) | «¿Necesito negociar antes de presentar esta demanda?» |
| [`tasacion-costas`](skills/tasacion-costas/SKILL.md) | «Me han dado traslado de esta tasación, ¿qué reviso?» |
| [`notificaciones-certificado`](skills/notificaciones-certificado/SKILL.md) | «¿Cuándo vence el plazo de esta notificación?» |
| [`gobernanza-ia-despacho`](skills/gobernanza-ia-despacho/SKILL.md) | «Redacta la política de IA de mi despacho» |

Mira un [ejemplo inventado](examples/ejemplo-sintetico.md) de lo que devuelve la primera.

## Cómo usarlas

**Sin instalar nada.** Abre la skill que te interese, copia su contenido y pégalo en tu IA antes de
la pregunta. También sirve como lista de comprobación en papel.

**En la aplicación de Claude.** [Descarga el repositorio](https://github.com/freadfer/skills-abogados-espana/archive/refs/heads/main.zip),
descomprímelo y comprime en un zip la carpeta de la skill (por ejemplo, `auditar-citas`). Después
súbelo en **Complementos > Agregar > Cargar complemento**. Los detalles están en la [ayuda de Claude](https://support.claude.com/es/articles/12512180-uso-de-skills-en-claude).

**En Claude Code.** Copia las carpetas a tus skills personales:

```bash
git clone https://github.com/freadfer/skills-abogados-espana.git
mkdir -p ~/.claude/skills
cp -r skills-abogados-espana/skills/* ~/.claude/skills/
```

Antes de pegar un documento, quita los datos de clientes o usa una herramienta aprobada por tu despacho.

## Principios

1. La IA propone; el abogado decide y firma.
2. Toda afirmación jurídica relevante lleva fuente oficial y fecha.
3. Sin datos de clientes en herramientas no aprobadas.
4. Si falta contexto local (plaza, producto, instancia), se dice; no se inventa.
5. Norma, guía y criterio orientativo no son lo mismo.

## Relacionado

- [BOE Answer Checker](https://github.com/freadfer/boe-answer-checker): contrasta una respuesta con el texto del BOE.
- [Plazos procesales](https://github.com/freadfer/plazos-procesales-espana): calcula vencimientos.
- [Gobernanza de IA para abogados](https://github.com/freadfer/ai-governance-for-lawyers-spain): guía y plantillas.

Los artículos citados se contrastaron con el BOE el 30-12-2026. Si algo ha cambiado, abre un issue
con la fuente. Licencia Apache-2.0. No es asesoramiento jurídico.

## Contribuir / Contributing

**Good first issues:** busca la etiqueta `good first issue`. Titular en inglés y detalle en español. Sin datos reales ni de clientes: solo ejemplos sintéticos o anonimizados.

