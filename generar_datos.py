"""Genera los datos sintéticos de Pazos Luscofusco (empresa ficticia).

Uso:
    python generar_datos.py                # semilla 42, resultado reproducible
    python generar_datos.py --semilla 7

Solo necesita la biblioteca estándar de Python 3.9 o superior.
"""
import argparse
import csv
import json
import random
from datetime import date, datetime, timedelta
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
INICIO, FIN = date(2025, 1, 1), date(2026, 12, 15)
N_CLIENTES, N_RESERVAS, N_RESENAS = 900, 4000, 600
N_ENSAYO = 40  # reseñas del fichero pequeño para enseñar en directo

PAZOS = [  # id, nombre, concello, provincia, habitaciones, tarifa media, peso de demanda
    (1, "Pazo do Solpor", "Fisterra", "A Coruña", 24, 128, 1.3),
    (2, "Pazo da Lúa Chea", "Cambados", "Pontevedra", 30, 142, 1.5),
    (3, "Pazo do Souto Vello", "Folgoso do Courel", "Lugo", 18, 104, 1.0),
    (4, "Pazo das Camelias Brancas", "Vedra", "A Coruña", 22, 135, 1.2),
    (5, "Pazo da Ribeira Fonda", "Castro Caldelas", "Ourense", 16, 118, 0.8),
    (6, "Pazo do Faro Novo", "Ribadeo", "Lugo", 20, 122, 1.0),
]
PAZO_PROBLEMA = 3
INICIO_PROBLEMA = date(2026, 10, 1)

NOMBRES = "Antía Brais Carme Duarte Erea Fiz Goretti Hadrián Iria Xoán Lúa Martiño Noa Olalla Paulo Quique Roi Sabela Tareixa Uxía Xiana Breixo Claire Hannah James João Marta Pedro Sofia Tom".split()
APELLIDOS = "Abelenda Bouzas Carballal Dorado Estévez Freire Golpe Lamas Mosquera Novo Outeiral Pazos Quintás Rial Seoane Tubío Varela Almeida Ferreira Miller Novak Schmidt Walker Dubois".split()
CANALES = [("Web propia", 0.38), ("Portal HostelWeb", 0.32), ("Portal ViaxaGal", 0.18), ("Teléfono", 0.12)]
PAISES = [("España", 0.66), ("Portugal", 0.14), ("Reino Unido", 0.09), ("Alemania", 0.06), ("Francia", 0.05)]
IDIOMA_PAIS = {"España": [("es", 0.72), ("gl", 0.28)], "Portugal": [("pt", 1)], "Reino Unido": [("en", 1)],
               "Alemania": [("en", 1)], "Francia": [("en", 1)]}
TEMAS = ["calefaccion_agua", "limpieza", "desayuno", "personal", "ruido", "wifi", "ubicacion"]

# Frases por idioma y tema: (positivas, negativas)
F = {
    "es": {
        "calefaccion_agua": (["La habitación estaba calentita y la ducha salía con mucha presión.", "Calefacción perfecta, ni un minuto de frío."],
                             ["La calefacción no funcionó en toda la noche.", "Nos duchamos con agua fría los dos días.", "El radiador de la habitación estaba helado y nadie lo arregló."]),
        "limpieza": (["Todo impecable, daba gusto entrar en la habitación.", "La limpieza, de diez."], ["El baño no estaba limpio al llegar.", "Había polvo en las mesillas y pelos en la ducha."]),
        "desayuno": (["El desayuno con productos de la zona es una maravilla.", "Las filloas del desayuno, inolvidables."], ["El desayuno fue escaso y el café estaba frío.", "A las nueve ya no quedaba casi nada en el desayuno."]),
        "personal": (["El personal nos trató como en casa.", "En recepción fueron amabilísimos."], ["En recepción nos atendieron con desgana.", "Tardamos cuarenta minutos en hacer la entrada."]),
        "ruido": (["Silencio absoluto, dormimos como nunca.", "Un sitio tranquilísimo."], ["Las paredes son de papel, se oye todo.", "Hubo ruido de una boda hasta las tres."]),
        "wifi": (["El wifi va de maravilla, pude teletrabajar.", "Buena conexión en todo el pazo."], ["El wifi se cortaba cada cinco minutos.", "Imposible conectarse desde la habitación."]),
        "ubicacion": (["La ubicación es preciosa, rodeada de naturaleza.", "Un entorno espectacular para pasear."], ["Está mal señalizado y cuesta llegar.", "El aparcamiento queda lejísimos de la entrada."]),
        "ok": ["Volveremos.", "Un edificio con mucho encanto.", "En general, una estancia agradable.", "El pazo es precioso."],
    },
    "gl": {
        "calefaccion_agua": (["O cuarto estaba quentiño e a ducha ía de marabilla.", "Calefacción perfecta."], ["A calefacción non funcionou en toda a noite.", "Tivemos que ducharnos con auga fría.", "O radiador estaba xeado e ninguén o arranxou."]),
        "limpieza": (["Todo limpísimo.", "A limpeza, de dez."], ["O baño non estaba limpo cando chegamos.", "Había po por todas partes."]),
        "desayuno": (["O almorzo con produtos da zona é unha marabilla.", "As filloas do almorzo, incribles."], ["O almorzo foi escaso e o café estaba frío.", "Ás nove xa non quedaba case nada."]),
        "personal": (["O persoal tratounos coma na casa.", "Moi boa xente na recepción."], ["Atendéronnos con desgana na recepción.", "Tardamos corenta minutos en facer a entrada."]),
        "ruido": (["Silencio total, durmimos de marabilla.", "Un sitio ben tranquilo."], ["As paredes son de papel, óese todo.", "Houbo ruído dunha voda ata as tres."]),
        "wifi": (["A wifi vai moi ben.", "Boa conexión en todo o pazo."], ["A wifi cortábase cada pouco.", "Imposible conectarse desde o cuarto."]),
        "ubicacion": (["O lugar é precioso, no medio da natureza.", "Unha contorna espectacular."], ["Está mal sinalizado e custa chegar.", "O aparcadoiro queda lonxe de máis."]),
        "ok": ["Voltaremos.", "Un edificio con moito encanto.", "En xeral, unha estadía agradable.", "O pazo é precioso."],
    },
    "pt": {
        "calefaccion_agua": (["O quarto estava quentinho e o duche era ótimo.", "Aquecimento perfeito."], ["O aquecimento não funcionou a noite toda.", "Tomámos duche de água fria.", "O radiador estava gelado e ninguém resolveu."]),
        "limpieza": (["Tudo impecável.", "Limpeza nota dez."], ["A casa de banho não estava limpa.", "Havia pó nas mesinhas."]),
        "desayuno": (["O pequeno-almoço com produtos locais é maravilhoso.", "Pequeno-almoço excelente."], ["O pequeno-almoço era fraco e o café estava frio.", "Às nove já não havia quase nada."]),
        "personal": (["A equipa recebeu-nos como família.", "Pessoal muito simpático."], ["Fomos atendidos com má vontade.", "Demorámos quarenta minutos a fazer o check-in."]),
        "ruido": (["Silêncio absoluto, dormimos muito bem.", "Um sítio muito calmo."], ["As paredes são finas, ouve-se tudo.", "Houve barulho de um casamento até às três."]),
        "wifi": (["O wifi funciona muito bem.", "Boa ligação em todo o lado."], ["O wifi caía de cinco em cinco minutos.", "Impossível ligar a partir do quarto."]),
        "ubicacion": (["A localização é linda, no meio da natureza.", "Um cenário espetacular."], ["Está mal sinalizado e é difícil chegar.", "O estacionamento fica muito longe."]),
        "ok": ["Voltaremos.", "Um edifício com muito encanto.", "No geral, uma estadia agradável.", "O solar é lindo."],
    },
    "en": {
        "calefaccion_agua": (["The room was warm and the shower was great.", "Heating worked perfectly."], ["The heating did not work all night.", "We had cold showers both days.", "The radiator was freezing and nobody fixed it."]),
        "limpieza": (["Everything was spotless.", "Cleaning was top notch."], ["The bathroom was not clean when we arrived.", "There was dust on the bedside tables."]),
        "desayuno": (["Breakfast with local products was wonderful.", "Best breakfast of our trip."], ["Breakfast was poor and the coffee was cold.", "By nine there was hardly anything left at breakfast."]),
        "personal": (["The staff made us feel at home.", "Reception could not have been nicer."], ["Reception staff could not care less.", "It took forty minutes to check in."]),
        "ruido": (["Total silence, we slept like babies.", "Such a peaceful place."], ["Paper-thin walls, you hear everything.", "There was noise from a wedding until three."]),
        "wifi": (["The wifi was fast enough to work.", "Good connection all over the place."], ["The wifi dropped every five minutes.", "Impossible to connect from the room."]),
        "ubicacion": (["The location is beautiful, surrounded by nature.", "Stunning surroundings for walking."], ["Poorly signposted and hard to find.", "The car park is miles from the entrance."]),
        "ok": ["We will be back.", "A building full of charm.", "Overall a pleasant stay.", "The manor house is gorgeous."],
    },
}
CONTACTO = {"es": "Llamadme al {t} o escribidme a {c}.", "gl": "Chamádeme ao {t} ou escribídeme a {c}.",
            "pt": "Liguem-me para {t} ou escrevam para {c}.", "en": "Call me on {t} or write to {c}."}


def elegir(rng, pares):
    return rng.choices([p[0] for p in pares], [p[1] for p in pares])[0]


def escribir_csv(ruta, columnas, filas, sep=","):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=sep, lineterminator="\n")
        w.writerow(columnas)
        w.writerows(filas)


def sql_valor(v):
    if v is None:
        return "NULL"
    if isinstance(v, (int, float)):
        return str(v)
    return "N'" + str(v).replace("'", "''") + "'"


def escribir_inserts(ruta, tabla, columnas, filas, cabecera):
    """INSERT en bloques de 500 filas (T-SQL admite 1.000 como máximo por VALUES)."""
    ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(cabecera + "\nSET NOCOUNT ON;\n")
        for i in range(0, len(filas), 500):
            f.write(f"\nINSERT INTO {tabla} ({', '.join(columnas)}) VALUES\n")
            f.write(",\n".join("(" + ", ".join(map(sql_valor, x)) + ")" for x in filas[i:i + 500]) + ";\n")


def generar_clientes(rng):
    filas = []
    for i in range(1, N_CLIENTES + 1):
        n, a = rng.choice(NOMBRES), rng.choice(APELLIDOS)
        alta = datetime.combine(INICIO - timedelta(days=rng.randint(1, 400)), datetime.min.time()) + timedelta(minutes=rng.randint(480, 1300))
        filas.append((i, f"{n} {a}", elegir(rng, PAISES), 1 if rng.random() < 0.35 else 0, alta.isoformat(sep=" ")))
    return filas


def generar_reservas(rng):
    dias = [INICIO + timedelta(days=d) for d in range((FIN - INICIO).days + 1)]
    pesos_mes = {1: .5, 2: .6, 3: .8, 4: 1.1, 5: 1.1, 6: 1.3, 7: 1.8, 8: 2.0, 9: 1.3, 10: 1.0, 11: .7, 12: .8}
    pesos = [pesos_mes[d.month] * (1.5 if d.weekday() in (4, 5) else 1) for d in dias]
    filas = []
    for _ in range(N_RESERVAS):
        entrada = rng.choices(dias, pesos)[0]
        p = rng.choices(PAZOS, [x[6] for x in PAZOS])[0]
        noches = rng.choices([1, 2, 3, 4, 7], [30, 40, 17, 9, 4])[0]
        creada = datetime.combine(entrada - timedelta(days=min(int(rng.expovariate(1 / 28)), 180)), datetime.min.time()) + timedelta(minutes=rng.randint(480, 1380))
        temporada = 1.25 if entrada.month in (7, 8) else 0.9 if entrada.month in (1, 2, 11) else 1
        importe = round(p[5] * temporada * noches * rng.uniform(0.85, 1.2), 2)
        prob_cancel = 0.10
        if p[0] == PAZO_PROBLEMA and entrada >= INICIO_PROBLEMA:
            prob_cancel = 0.24
        estado = "Cancelada" if rng.random() < prob_cancel else "Completada"
        if estado == "Cancelada":
            margen = max(int((datetime.combine(entrada, datetime.min.time()) - creada).total_seconds() // 60), 60)
            modificada = creada + timedelta(minutes=rng.randint(30, margen))
        else:
            modificada = datetime.combine(entrada + timedelta(days=noches), datetime.min.time()) + timedelta(hours=12)
        filas.append([p[0], rng.randint(1, N_CLIENTES), creada, entrada, noches, rng.choices([1, 2, 3, 4], [15, 65, 10, 10])[0],
                      elegir(rng, CANALES), importe, estado, modificada])
    filas.sort(key=lambda x: (x[2], x[3]))
    return [(i, r[0], r[1], r[2].isoformat(sep=" "), r[3].isoformat(), (r[3] + timedelta(days=r[4])).isoformat(), r[4], r[5], r[6], r[7],
             r[8], r[9].isoformat(sep=" ")) for i, r in enumerate(filas, 1)]


def variante_nombre(rng, nombre):
    r = rng.random()
    if r < 0.70:
        return nombre
    if r < 0.80:
        return nombre.upper()
    if r < 0.90:
        return "  " + nombre + " "
    return nombre.lower()


def generar_resenas(rng, reservas, clientes):
    pais = {c[0]: c[2] for c in clientes}
    completas = [r for r in reservas if r[10] == "Completada" and r[5] <= "2026-12-10"]
    otono = [r for r in completas if r[4] >= INICIO_PROBLEMA.isoformat()]
    # El pazo con la avería acumula más reseñas ese otoño: la gente escribe cuando pasa frío
    elegidas = []
    for p in PAZOS:
        suyas = [r for r in otono if r[1] == p[0]]
        elegidas += rng.sample(suyas, min(len(suyas), 28 if p[0] == PAZO_PROBLEMA else 16))
    anteriores = [r for r in completas if r[4] < INICIO_PROBLEMA.isoformat()]
    elegidas += rng.sample(anteriores, N_RESENAS - len(elegidas))
    nombre = {p[0]: p[1] for p in PAZOS}
    crudas, verdad = [], []
    for r in elegidas:
        idioma = elegir(rng, IDIOMA_PAIS[pais[r[2]]])
        t = F[idioma]
        averia = r[1] == PAZO_PROBLEMA and r[4] >= INICIO_PROBLEMA.isoformat() and rng.random() < 0.70
        if averia:
            tema, sentimiento = "calefaccion_agua", "negativo"
        else:
            tema = rng.choices(TEMAS, [6, 14, 20, 20, 12, 11, 17])[0]
            sentimiento = rng.choices(["positivo", "negativo"], [76, 24])[0]
        frase = rng.choice(t[tema][0 if sentimiento == "positivo" else 1])
        partes = [frase, rng.choice(t["ok"])] if averia or rng.random() < 0.6 else [frase]
        rng.shuffle(partes)
        # Con la avería la nota sigue siendo buena: el edificio gusta y la queja solo está en el texto
        if averia:
            nota5 = rng.choices([3, 4, 5], [30, 55, 15])[0]
        elif sentimiento == "positivo":
            nota5 = rng.choices([4, 5], [40, 60])[0]
        else:
            nota5 = rng.choices([1, 2, 3], [15, 45, 40])[0]
        contacto = sentimiento == "negativo" and rng.random() < 0.18
        if contacto:
            partes.append(CONTACTO[idioma].format(t="600 000 000", c=f"cliente{r[2]}@example.com"))
        portal = r[8] if r[8].startswith("Portal") else "Encuesta propia"
        fecha = date.fromisoformat(r[5]) + timedelta(days=rng.randint(0, 5))
        texto = " ".join(partes)
        if rng.random() < 0.12:
            texto = "  " + texto.replace(" ", "  ", 2) + " "
        crudas.append([r[0], variante_nombre(rng, nombre[r[1]]), fecha, portal, nota5 * 2 if portal == "Portal HostelWeb" else nota5, texto])
        verdad.append([idioma, sentimiento, tema, "si" if contacto else "no"])
    orden = sorted(range(len(crudas)), key=lambda i: (crudas[i][2], crudas[i][0]))
    crudas = [[f"R{n:04d}"] + crudas[i] for n, i in enumerate(orden, 1)]
    verdad = [[f"R{n:04d}"] + verdad[i] for n, i in enumerate(orden, 1)]
    return crudas, verdad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--semilla", type=int, default=42)
    rng = random.Random(ap.parse_args().semilla)
    datos, sql = RAIZ / "datos", RAIZ / "sql"

    clientes = generar_clientes(rng)
    reservas = generar_reservas(rng)
    crudas, verdad = generar_resenas(rng, reservas, clientes)

    c_pazos = ["pazo_id", "nombre", "concello", "provincia", "habitaciones", "tarifa_media_eur", "modificado_en"]
    f_pazos = [p[:6] + ("2024-12-01 09:00:00",) for p in PAZOS]
    c_cli = ["cliente_id", "nombre", "pais", "programa_fidelidad", "modificado_en"]
    c_res = ["reserva_id", "pazo_id", "cliente_id", "creada_en", "fecha_entrada", "fecha_salida", "noches", "huespedes", "canal", "importe_eur", "estado", "modificado_en"]
    for n, c, f in (("pazos", c_pazos, f_pazos), ("clientes", c_cli, clientes), ("reservas", c_res, reservas)):
        escribir_csv(datos / "operacional" / f"{n}.csv", c, f)
    cab = "-- Generado por generar_datos.py. Datos ficticios de Pazos Luscofusco."
    escribir_inserts(sql / "02_cargar_pazos_clientes.sql", "dbo.pazos", c_pazos, f_pazos, cab)
    tmp = sql / "_tmp.sql"
    escribir_inserts(tmp, "dbo.clientes", c_cli, clientes, "")
    with open(sql / "02_cargar_pazos_clientes.sql", "a", encoding="utf-8") as f:
        f.write(tmp.read_text(encoding="utf-8").replace("SET NOCOUNT ON;\n", "", 1))
    tmp.unlink()
    mitad = len(reservas) // 2
    escribir_inserts(sql / "03_cargar_reservas_1.sql", "dbo.reservas", c_res, reservas[:mitad], cab)
    escribir_inserts(sql / "04_cargar_reservas_2.sql", "dbo.reservas", c_res, reservas[mitad:], cab)

    # Reseñas: exportación «tal y como llega» de los portales, con duplicados
    c_cruda = ["resena_id", "reserva_id", "pazo", "fecha", "portal", "puntuacion", "texto"]
    fmt = [[x[0], x[1], x[2], x[3].strftime("%d/%m/%Y"), x[4], x[5], x[6]] for x in crudas]
    dup = rng.sample(range(len(fmt)), 12)
    completas = sorted(fmt + [fmt[i] for i in dup], key=lambda x: x[0])
    escribir_csv(datos / "resenas" / "resenas_portales.csv", c_cruda, completas, ";")
    escribir_csv(datos / "resenas" / "verdad_resenas.csv", ["resena_id", "idioma", "sentimiento", "tema", "contiene_contacto"], verdad)

    # Fichero corto para el directo: garantiza quejas de la avería, los cuatro idiomas y contactos
    i_averia = [i for i, x in enumerate(crudas) if x[2].strip().lower() == PAZOS[PAZO_PROBLEMA - 1][1].lower()
                and x[3] >= INICIO_PROBLEMA and verdad[i][3] == "calefaccion_agua" and verdad[i][2] == "negativo"]
    sel = set(rng.sample(i_averia, 8))
    for idioma in ("es", "gl", "pt", "en"):
        sel |= set(rng.sample([i for i in range(len(crudas)) if verdad[i][1] == idioma and i not in sel], 6))
    sel |= set(rng.sample([i for i in range(len(crudas)) if verdad[i][4] == "si" and i not in sel], 4))
    sel |= set(rng.sample([i for i in range(len(crudas)) if i not in sel], N_ENSAYO - len(sel)))
    escribir_csv(datos / "resenas" / "resenas_directo.csv", c_cruda, [fmt[i] for i in sorted(sel)], ";")

    # Plan B: respuesta SIMULADA del paso de IA, con fallos a propósito. No procede de ningún modelo.
    sim = []
    for x, v in zip(crudas, verdad):
        s, t = v[2], v[3]
        if rng.random() < 0.05:
            t = rng.choice([z for z in TEMAS if z != t])
        if rng.random() < 0.03:
            s = "neutro"
        sim.append([x[0], json.dumps({"idioma": v[1], "sentimiento": s, "tema": t}, ensure_ascii=False)])
    escribir_csv(datos / "plan_b" / "respuesta_ia_simulada.csv", ["resena_id", "respuesta_ia"], sim)

    print(f"pazos {len(f_pazos)} · clientes {len(clientes)} · reservas {len(reservas)}")
    print(f"reseñas {len(crudas)} (+{len(dup)} duplicadas) · directo {len(sel)} · avería {len(i_averia)}")


if __name__ == "__main__":
    main()
