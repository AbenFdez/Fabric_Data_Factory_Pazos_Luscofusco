# Prompts para el nuevo Copilot de Dataflow Gen2

Es la novedad de Ignite que se enseña en directo. Está en **vista previa**. Úsalos en `df_resenas_directo`, uno a uno y con `resenas_origen` seleccionada.

**1 · Entender**

```text
Explica qué pasos tiene esta consulta y qué problemas de calidad ves en las columnas pazo, puntuacion y texto.
```

Así respondió en el ensayo del 27 de diciembre de 2026, sabiendo solo en qué tres columnas mirar:

| Problema | ¿Lo encontró? |
|---|---|
| Pazos con espacios y con mayúsculas distintas | Sí, con ejemplos |
| Notas sobre 5 y sobre 10 según el portal | Sí. Avisa de que habría que confirmarlo |
| Correos y teléfonos en el texto | Sí. Pide tratar la privacidad antes de compartirlo |
| Cuatro idiomas mezclados | Sí |
| `R0497`: un 10 con un radiador helado | Sí, y nadie le preguntó por ella |

También detectó que el paso `Fila` había quedado sin usar después de cambiar el origen. Terminó con *«No he modificado la consulta ni aplicado correcciones»*.

<img src="../docs/capturas/64-copilot-explica-1.png" alt="Copilot explica los pasos de la consulta y los problemas de la columna pazo" width="420"> <img src="../docs/capturas/65-copilot-explica-2.png" alt="Copilot señala las escalas de notas, los datos personales y la reseña R0497" width="420">

**2 · Crear**

```text
Crea una consulta nueva a partir de resenas_origen que quite espacios al principio y al final de la columna pazo, unifique mayúsculas y minúsculas y cuente las reseñas por pazo, de más a menos. No modifiques resenas_origen.
```

Resultado correcto: **seis filas**, una por pazo, que suman **40** reseñas. En el ensayo acertó a la primera:

| Pazo | Reseñas |
|---|---:|
| Pazo do Souto Vello | 15 |
| Pazo da Lúa Chea | 6 |
| Pazo das Camelias Brancas | 5 |
| Pazo do Faro Novo | 5 |
| Pazo do Solpor | 5 |
| Pazo da Ribeira Fonda | 4 |
| **Total** | **40** |

![Copilot crea la consulta resenas_por_pazo con seis filas](../docs/capturas/66-copilot-crea-consulta.png)

- **No tocó la consulta original:** creó `resenas_por_pazo`, con sus pasos a la vista. No pidió aprobación, porque solo añadía algo nuevo.
- **Lo que hay que mirar:** unificó los nombres en **mayúsculas**. El recuento es correcto, pero `PAZO DO SOLPOR` no es el nombre oficial. `fn_preparar_resenas` sí usa el nombre oficial.
- **Antes de la charla**, borra `resenas_por_pazo` para poder crearla en directo.

**3 · Revisar**

```text
Explica en una frase cada paso de la consulta que acabas de crear.
```

## Qué contar mientras responde

- **Copilot trabaja aquí sobre los datos sin limpiar**, con correos y teléfonos ficticios. Con datos reales, úsalo después de quitar los datos personales y según las normas de tu organización.
- Pide aprobación antes de sustituir o borrar contenido, según Microsoft. Léelo antes de aceptar. Al crear una consulta nueva no la pidió.
- La respuesta cambia de una vez a otra. Lo que se comprueba es el resultado: seis pazos y 40 reseñas.
- Copilot ayuda a **construir** el flujo. AI Prompt **se ejecuta dentro** de él, fila a fila. Son cosas distintas.
- `fn_preparar_resenas` está escrita y revisada de antemano porque quita los datos personales: ese paso no se improvisa.
