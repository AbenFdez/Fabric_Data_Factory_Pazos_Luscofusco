// resenas_origen: lee bronze.resenas_portales del lakehouse.
// Sustituye los dos identificadores por los tuyos: están en la URL de tu lakehouse,
// .../groups/<workspaceId>/lakehouses/<lakehouseId>
let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "TU_WORKSPACE_ID"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "TU_LAKEHOUSE_ID"]}[Data],
  Fila = Table.SelectRows(#"Navigation 1", each Text.EndsWith(Text.From([Id]) ?? "", "resenas_portales")),
  Tabla = Fila{0}[Data]
in
  Tabla
