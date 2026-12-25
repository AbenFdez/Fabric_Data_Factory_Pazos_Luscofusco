// fn_validar_ia: convierte respuesta_ia (JSON) en columnas y comprueba cada valor.
// Lo que no se puede leer o no está en la lista se marca con ia_valida = false.
(tabla as table) as table =>
let
    Idiomas = {"es", "gl", "pt", "en"},
    Sentimientos = {"positivo", "negativo", "neutro"},
    Temas = {"calefaccion_agua", "limpieza", "desayuno", "personal", "ruido", "wifi", "ubicacion"},

    // Algunos modelos rodean el JSON con texto: se lee desde la primera { hasta la última }
    Leer = (valor as any) as record =>
        let
            t = Text.From(valor) ?? "",
            ini = Text.PositionOf(t, "{"),
            fin = Text.PositionOf(t, "}", Occurrence.Last),
            r = if ini >= 0 and fin > ini
                then (try Json.Document(Text.Range(t, ini, fin - ini + 1)) otherwise [])
                else []
        in if r is record then r else [],
    Valor = (r as record, campo as text, lista as list) as nullable text =>
        let v = try Text.Lower(Text.Trim(Text.From(Record.FieldOrDefault(r, campo, "")))) otherwise ""
        in if List.Contains(lista, v) then v else null,

    ConRegistro = Table.AddColumn(tabla, "_ia", each try Leer([respuesta_ia]) otherwise [], type record),
    ConIdioma = Table.AddColumn(ConRegistro, "idioma", each Valor([_ia], "idioma", Idiomas), type nullable text),
    ConSentimiento = Table.AddColumn(ConIdioma, "sentimiento", each Valor([_ia], "sentimiento", Sentimientos), type nullable text),
    ConTema = Table.AddColumn(ConSentimiento, "tema", each Valor([_ia], "tema", Temas), type nullable text),
    ConValida = Table.AddColumn(ConTema, "ia_valida", each [idioma] <> null and [sentimiento] <> null and [tema] <> null, type logical),
    ConOrigen = Table.AddColumn(ConValida, "origen_ia", each "ai_prompt", type text),
    Resultado = Table.SelectColumns(ConOrigen, {
        "resena_id", "reserva_id", "pazo", "fecha", "portal", "puntuacion_5", "texto_seguro",
        "idioma", "sentimiento", "tema", "ia_valida", "origen_ia"})
in
    Resultado
