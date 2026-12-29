---
    name: auditar-citas
    description: Auditar citas jurídicas contra fuentes oficiales y detectar citas inventadas, derogadas o inexactas.
    ---

    # auditar-citas

    Auditar citas jurídicas contra fuentes oficiales y detectar citas inventadas, derogadas o inexactas.

    ## Flujo

    1. Extrae cada cita: norma, artículo, sentencia, ECLI/ROJ y afirmación que apoya.
2. Contrasta con BOE/CENDOJ/TC/TJUE según corresponda; anota identificador y fecha de versión.
3. Clasifica: apoyada / a revisar / sin apoyo / derogada o sustituida.
4. Marca números, plazos e importes que no estén en la fuente.
5. Devuelve tabla cita → fuente → veredicto → corrección propuesta. No reescribas en silencio.

    ## Salida

    Resumen en una frase, tabla o checklist, fuentes con fecha, huecos y siguiente acción humana.

    ## Límites

    No sustituye el criterio del abogado. No uses datos reales de clientes en herramientas
    no aprobadas. Si una fuente no se puede contrastar, dilo expresamente.
