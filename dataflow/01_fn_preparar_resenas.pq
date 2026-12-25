// fn_preparar_resenas: limpia la exportación de los portales ANTES de llamar a la IA.
// Entrada: tabla con las columnas del CSV, todas como texto.
// Salida: una fila por reseña, nombre oficial del pazo, nota de 1 a 5 y texto sin datos de contacto.
(tabla as table) as table =>
let
    Pazos = {
        "Pazo do Solpor", "Pazo da Lúa Chea", "Pazo do Souto Vello",
        "Pazo das Camelias Brancas", "Pazo da Ribeira Fonda", "Pazo do Faro Novo"
    },
    NombreOficial = (valor as nullable text) as nullable text =>
        let clave = Text.Lower(Text.Trim(valor ?? ""))
        in List.First(List.Select(Pazos, each Text.Lower(_) = clave), null),

    // Quita espacios repetidos y sustituye correos y teléfonos por una etiqueta.
    // Regla sencilla: cualquier palabra con tres o más cifras se trata como teléfono.
    TextoSeguro = (valor as nullable text) as text =>
        let
            palabras = List.Select(Text.Split(Text.Trim(valor ?? ""), " "), each _ <> ""),
            marcadas = List.Transform(palabras, each
                if Text.Contains(_, "@") then "[correo]"
                else if Text.Length(Text.Select(_, {"0".."9"})) >= 3 then "[tel]"
                else _),
            unido = Text.Combine(marcadas, " ")
        in Text.Replace(Text.Replace(unido, "[tel] [tel] [tel]", "[teléfono]"), "[tel]", "[teléfono]"),

    SinDuplicados = Table.Distinct(tabla, {"resena_id"}),
    ConPazo = Table.TransformColumns(SinDuplicados, {{"pazo", NombreOficial, type nullable text}}),
    ConFecha = Table.TransformColumns(ConPazo, {{"fecha", each Date.FromText(_, [Format = "dd/MM/yyyy", Culture = "es-ES"]), type date}}),
    ConReserva = Table.TransformColumns(ConFecha, {{"reserva_id", each Number.FromText(Text.From(_)), Int64.Type}}),
    // HostelWeb puntúa de 1 a 10; los demás, de 1 a 5
    ConNota = Table.AddColumn(ConReserva, "puntuacion_5", each
        let n = Number.FromText(Text.From([puntuacion]))
        in if [portal] = "Portal HostelWeb" then n / 2 else n, type number),
    ConTexto = Table.AddColumn(ConNota, "texto_seguro", each TextoSeguro([texto]), type text),
    // El texto original no sale de aquí: a la IA y al lakehouse solo llega texto_seguro
    Resultado = Table.SelectColumns(ConTexto, {"resena_id", "reserva_id", "pazo", "fecha", "portal", "puntuacion_5", "texto_seguro"})
in
    Resultado
