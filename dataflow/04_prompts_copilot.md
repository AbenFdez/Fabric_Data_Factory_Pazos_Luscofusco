# Prompts para el nuevo Copilot de Dataflow Gen2

Es la novedad de Ignite que se enseña en directo. Está en **vista previa**. Úsalos en `df_resenas_directo`, uno a uno y con `resenas_origen` seleccionada.

**1 · Entender**

```text
Explica qué pasos tiene esta consulta y qué problemas de calidad ves en las columnas pazo, puntuacion y texto.
```

**2 · Crear**

```text
Crea una consulta nueva a partir de resenas_origen que quite espacios al principio y al final de la columna pazo, unifique mayúsculas y minúsculas y cuente las reseñas por pazo, de más a menos. No modifiques resenas_origen.
```

Resultado correcto: **seis filas**, una por pazo, que suman **40** reseñas.

**3 · Revisar**

```text
Explica en una frase cada paso de la consulta que acabas de crear.
```

## Qué contar mientras responde

- **Copilot trabaja aquí sobre los datos sin limpiar**, con correos y teléfonos ficticios. Con datos reales, úsalo después de quitar los datos personales y según las normas de tu organización.
- Pide aprobación antes de sustituir o borrar contenido. Léelo antes de aceptar.
- La respuesta cambia de una vez a otra. Lo que se comprueba es el resultado: seis pazos y 40 reseñas.
- Copilot ayuda a **construir** el flujo. AI Prompt **se ejecuta dentro** de él, fila a fila. Son cosas distintas.
- `fn_preparar_resenas` está escrita y revisada de antemano porque quita los datos personales: ese paso no se improvisa.
