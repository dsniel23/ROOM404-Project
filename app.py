
import flet as ft
import flet_audio as fta
import json
from pathlib import Path


def main(page: ft.Page):

    # =====================================
    # CONFIGURACIÓN
    # =====================================

    page.title = "ROOM 404"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.spacing = 0
    page.bgcolor = "#100D18"

    # =====================================
    # REPRODUCTORES DE AUDIO
    # =====================================

    musica = fta.Audio(
        src="musica_ambiente.mp3",
        autoplay=False,
        volume=0.25,
        release_mode=fta.ReleaseMode.LOOP
    )

    sonidos = {
        "escritorio": fta.Audio(src="Escritorio.mp3", volume=0.8),
        "computadora": fta.Audio(src="computadora.mp3", volume=0.8),
        "telefono": fta.Audio(src="Telefono.mp3", volume=0.8),
        "documentos": fta.Audio(src="Documento.mp3", volume=0.8),
        "panel": fta.Audio(src="Panel.mp3", volume=0.8),
        "espejo": fta.Audio(src="Espejo.mp3", volume=0.8),
        "archivador": fta.Audio(src="Archivador.mp3", volume=0.8),
        "monitor": fta.Audio(src="Monitor.mp3", volume=0.8),
        "puerta1": fta.Audio(src="Puerta.mp3", volume=0.8),
        "puerta2": fta.Audio(src="Puerta.mp3", volume=0.8),
        "puerta3": fta.Audio(src="Puerta.mp3", volume=0.8),
        "puerta5": fta.Audio(src="Puerta.mp3", volume=0.8),
        "puerta6": fta.Audio(src="Puerta.mp3", volume=0.8)
    }

    async def iniciar_musica():
        nonlocal musica_iniciada

        if not musica_iniciada:
            await musica.play()
            musica_iniciada = True

    page.services.append(musica)

    for reproductor in sonidos.values():
        page.services.append(reproductor)

    page.window.width = 900
    page.window.height = 700

    # =====================================
    # PERSONALIZACIÓN
    # =====================================

    # Añade FuenteRoom404.ttf dentro de assets para usar tu fuente personalizada.
    # Si prefieres una fuente del sistema, cambia FUENTE por "Arial".
    FUENTE = "Orbitron"
    page.fonts = {
        "Orbitron": "Orbitron-Regular.ttf",
        "ShareTechMono": "ShareTechMono-Regular.ttf",
        "BebasNeue": "BebasNeue-Regular.ttf"
        }
    page.theme = ft.Theme(font_family=FUENTE)

    COLOR_TEXTO = "#F2E9E7"
    COLOR_PRINCIPAL = "#D45B52"
    COLOR_BOTONES = "#713B42"
    COLOR_PANEL = "#DD211719"

    # False = zonas invisibles. True = muestra las zonas para ajustar posiciones.
    MOSTRAR_ZONAS = False
    COLOR_ZONAS = "#554A2870"
    COLOR_BORDE_ZONAS = "#B58AFF"

    # Resolución de referencia usada para ubicar los objetos en los fondos.
    ANCHO_REFERENCIA = 1400
    ALTO_REFERENCIA = 700

    # Coloca estas tres imágenes dentro de assets.
    FONDOS_FINALES = {
        "escapar": "FinalEscapar.jpg",
        "reemplazar": "FinalReemplazar.jpg",
        "verdad": "FinalVerdad.jpg"
    }

    # =====================================
    # VARIABLES
    # =====================================

    # Estado de desarrollo: permite recuperar la misma pantalla cuando Flet
    # reinicia la app al detectar cambios en el código.
    ARCHIVO_ESTADO = Path(__file__).resolve().parent / ".room404_dev_state.json"

    vista_actual = "menu"
    detalle_objeto_actual = None
    detalle_texto_actual = ""
    final_texto_actual = ""
    final_imagen_actual = ""
    escena = 1
    mensaje = "Despiertas en una habitación desconocida..."
    partida_iniciada = False
    inventario = []
    musica_iniciada = False

    progreso = {
        "llave": False,
        "cinta": False,
        "tarjeta": False,
        "fragmento": False,
        "codigo_archivo": False
    }

    def guardar_estado():
        """Guarda el progreso y la pantalla actual para recuperarlos al recargar."""
        estado = {
            "vista_actual": vista_actual,
            "escena": escena,
            "mensaje": mensaje,
            "partida_iniciada": partida_iniciada,
            "inventario": inventario,
            "progreso": progreso,
            "detalle_objeto_actual": detalle_objeto_actual,
            "detalle_texto_actual": detalle_texto_actual,
            "final_texto_actual": final_texto_actual,
            "final_imagen_actual": final_imagen_actual,
        }
        try:
            ARCHIVO_ESTADO.write_text(
                json.dumps(estado, ensure_ascii=False, indent=2),
                encoding="utf-8"
            )
        except OSError as error:
            print("[ROOM 404] No se pudo guardar el estado:", error)

    def cargar_estado():
        """Recupera el último estado guardado, si existe."""
        nonlocal vista_actual, escena, mensaje, partida_iniciada
        nonlocal inventario, progreso
        nonlocal detalle_objeto_actual, detalle_texto_actual
        nonlocal final_texto_actual, final_imagen_actual

        if not ARCHIVO_ESTADO.exists():
            return

        try:
            estado = json.loads(ARCHIVO_ESTADO.read_text(encoding="utf-8"))
            vista_actual = estado.get("vista_actual", "menu")
            escena = int(estado.get("escena", 1))
            mensaje = estado.get("mensaje", mensaje)
            partida_iniciada = bool(estado.get("partida_iniciada", False))
            inventario = estado.get("inventario", [])
            progreso_guardado = estado.get("progreso", {})
            progreso.update(progreso_guardado)
            detalle_objeto_actual = estado.get("detalle_objeto_actual")
            detalle_texto_actual = estado.get("detalle_texto_actual", "")
            final_texto_actual = estado.get("final_texto_actual", "")
            final_imagen_actual = estado.get("final_imagen_actual", "")
        except (OSError, json.JSONDecodeError, TypeError, ValueError) as error:
            print("[ROOM 404] No se pudo recuperar el estado:", error)

    cargar_estado()

    # =====================================
    # IMÁGENES
    # =====================================

    habitaciones = {
    1: ("HABITACIÓN 01", "Despertar.jpg"),
    2: ("EL PASILLO", "Pasillo.jpg"),
    3: ("LA OFICINA", "Oficina.jpg"),
    4: ("EL LABORATORIO", "Laboratorio.jpg"),
    5: ("LA HABITACIÓN IMPOSIBLE", "Imposible.jpg"),
    6: ("EL ARCHIVO", "Archivos.jpg"),
    7: ("CONTROL CENTRAL", "Control.jpg"),
    8: ("ROOM 404", "Room404.jpg")
}

    detalles = {
    "escritorio": "Escritorio.jpg",
    "computadora": "Computadora.jpg",
    "telefono": "Telefono.jpg",
    "documentos": "Documentos.jpg",
    "panel": "Panel.jpg",
    "espejo": "Espejo.jpg",
    "archivador": "Archivador.jpg",
    "monitor": "Monitor.jpg"
}

    # =====================================
    # ESTILO
    # =====================================

    def estilo_boton():
        return ft.ButtonStyle(
            bgcolor=COLOR_BOTONES,
            color=COLOR_TEXTO,
        )

    # Estilo exclusivo del menú: fondo completamente transparente.
    def estilo_boton_menu():
        return ft.ButtonStyle(
            bgcolor="#00000000",
            color=COLOR_TEXTO
        )

    # =====================================
    # MOSTRAR CAPAS A PANTALLA COMPLETA
    # =====================================

    def mostrar_stack(elementos):

        page.clean()

        page.add(
            ft.Container(
                expand=True,
                content=ft.Stack(
                    expand=True,
                    fit=ft.StackFit.EXPAND,
                    controls=elementos
                )
            )
        )

        page.update()

    # =====================================
    # MENÚ PRINCIPAL
    # =====================================

    def inicio(e=None):
        mostrar_menu()

    def mostrar_menu(aviso=""):
        nonlocal vista_actual
        vista_actual = "menu"
        guardar_estado()

        botones = ft.Column(
            controls=[
                *(
                    [
                        ft.Text(
                            aviso,
                            color=COLOR_TEXTO,
                            size=14,
                            text_align=ft.TextAlign.CENTER
                        )
                    ] if aviso else []
                ),

                ft.Button(
                    "",
                    width=225,
                    height=65,
                    on_click=nueva_partida,
                    style=estilo_boton_menu()
                ),

                ft.Button(
                    "",
                    width=225,
                    height=65,
                    on_click=continuar,
                    style=estilo_boton_menu()
                ),

                ft.Button(
                    "",
                    width=225,
                    height=65,
                    on_click=lambda e: page.window.close(),
                    style=estilo_boton_menu()
                )
            ],
            spacing=40,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            tight=True
        )

        mostrar_stack([
            ft.Container(
                expand=True,
                image=ft.DecorationImage(
                    src="MenuInicio.jpg",
                    fit=ft.BoxFit.COVER
                ),
                ignore_interactions=True
            ),

        ft.Container(
            expand=True,
            alignment=ft.Alignment.BOTTOM_CENTER,
            padding=ft.Padding.only(bottom=45),
            content=botones
        )
    ])
    # =====================================
    # NUEVA PARTIDA
    # =====================================

    
    async def nueva_partida(e=None):

        nonlocal escena, mensaje, partida_iniciada
        nonlocal inventario, progreso

        escena = 1
        mensaje = "Despiertas en una habitación desconocida..."
        partida_iniciada = True
        inventario = []

        progreso = {
            "llave": False,
            "cinta": False,
            "tarjeta": False,
            "fragmento": False,
            "codigo_archivo": False
        }

        mostrar_escena()

        try:
            await iniciar_musica()
        except Exception as error:
            print("Error al iniciar la música:", error)


    # =====================================
    # CONTINUAR
    # =====================================

    
    async def continuar(e=None):

        if partida_iniciada:
            mostrar_escena()

            try:
                await iniciar_musica()
            except Exception as error:
                print("Error al iniciar la música:", error)

        else:
            mostrar_menu("Todavía no has iniciado una partida.")



    # =====================================
    # DETALLE DE OBJETOS
    # =====================================

    def mostrar_detalle(objeto, texto):
        nonlocal vista_actual, detalle_objeto_actual, detalle_texto_actual
        vista_actual = "detalle"
        detalle_objeto_actual = objeto
        detalle_texto_actual = texto
        guardar_estado()

        imagen_objeto = detalles.get(objeto)

        print("[ROOM 404] Objeto seleccionado:", objeto)
        print("[ROOM 404] Imagen que se va a cargar:", imagen_objeto)

        if not imagen_objeto:
            print("[ROOM 404] ERROR: No hay imagen asignada para", objeto)
            return

        contenido = [
            ft.Text(
                texto,
                size=16,
                color=COLOR_TEXTO,
                text_align=ft.TextAlign.CENTER,
                font_family="ShareTechMono"
            )
        ]

        # PANEL: CÓDIGO 404
        if objeto == "panel":
            campo404 = ft.TextField(
                label="Introduce el código",
                width=220,
                text_align=ft.TextAlign.CENTER
            )

            def validar_panel(e):
                nonlocal escena, mensaje

                if campo404.value and campo404.value.strip() == "404":
                    escena = 5
                    mensaje = "El panel se desbloquea..."
                    mostrar_escena()
                else:
                    mostrar_detalle(
                        "panel",
                        "Código incorrecto. Inténtalo nuevamente."
                    )

            contenido.append(campo404)
            contenido.append(
                ft.Button(
                    "CONFIRMAR",
                    width=220,
                    on_click=validar_panel,
                    style=estilo_boton()
                )
            )

        contenido.append(
            ft.Button(
                content=ft.Row(
                    controls=[
                        ft.Text(
                            "VOLVER A LA HABITACIÓN",
                            text_align=ft.TextAlign.CENTER,
                            expand=True
                        )
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                width=250,
                height=45,
                on_click=lambda e: mostrar_escena(),
                style=estilo_boton()
            )
        )
        # FONDO FIJADO A LOS CUATRO BORDES DEL STACK
        fondo = ft.Container(
            left=0,
            top=0,
            right=0,
            bottom=0,
            image=ft.DecorationImage(
                src=imagen_objeto,
                fit=ft.BoxFit.COVER
            ),
            ignore_interactions=True
        )

        titulo = ft.Container(
            left=0,
            right=0,
            top=20,
            alignment=ft.Alignment.CENTER,
            content=ft.Text(
                objeto.upper(),
                size=26,
                color=COLOR_TEXTO,
                weight=ft.FontWeight.BOLD,
                text_align=ft.TextAlign.CENTER
            )
        )

        capa_botones = ft.Container(
            left=20,
            right=20,
            bottom=25,
            padding=15,
            bgcolor="#DD110D00",
            border_radius=12,
            content=ft.Column(
                controls=contenido,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
                tight=True
            )
        )

        # LIMPIAR LA PANTALLA ANTERIOR Y MOSTRAR EL OBJETO
        mostrar_stack([fondo, titulo, capa_botones])

    # =====================================
    # INTERACCIONES
    # =====================================

    def interactuar(objeto):

        nonlocal escena, mensaje

        if objeto == "escritorio":

            if not progreso["llave"]:
                progreso["llave"] = True
                inventario.append("Llave")
                texto = "Encontraste una llave sobre el escritorio."
            else:
                texto = "Ya revisaste el escritorio."

            mostrar_detalle(objeto, texto)

        elif objeto == "computadora":

            mostrar_detalle(
                objeto,
                "La computadora muestra un mensaje: "
                "NO DEBISTE DESPERTAR."
            )

        elif objeto == "telefono":

            if not progreso["cinta"]:
                progreso["cinta"] = True
                inventario.append("Grabación")
                texto = (
                    "Escuchas una grabación: "
                    "Sujeto 404, no confíes en las grabaciones."
                )
            else:
                texto = "La grabación no contiene nada más."

            mostrar_detalle(objeto, texto)

        elif objeto == "documentos":

            if not progreso["tarjeta"]:
                progreso["tarjeta"] = True
                inventario.append("Tarjeta de acceso")
                texto = "Encontraste una tarjeta de acceso."
            else:
                texto = "Ya revisaste los documentos."

            mostrar_detalle(objeto, texto)

        elif objeto == "panel":

            mostrar_detalle(
                objeto,
                "El panel solicita un código de seguridad."
            )

        elif objeto == "espejo":

            if not progreso["fragmento"]:
                progreso["fragmento"] = True
                inventario.append("Fragmento")
                texto = (
                    "El espejo revela una habitación diferente. "
                    "Encuentras un fragmento extraño."
                )
            else:
                texto = "El espejo refleja una habitación vacía."

            mostrar_detalle(objeto, texto)

        elif objeto == "archivador":

            if not progreso["codigo_archivo"]:
                progreso["codigo_archivo"] = True
                inventario.append("Nota con código 333")
                texto = "Encuentras una nota que dice: EL NÚMERO ES 333."
            else:
                texto = "La nota sigue indicando el código 333."

            mostrar_detalle(objeto, texto)

        elif objeto == "monitor":

            mostrar_detalle(
                objeto,
                "Los monitores muestran imágenes tuyas "
                "antes de despertar. Tú también eras parte "
                "del experimento."
            )

        # =================================
        # PUERTAS
        # =================================

        elif objeto == "puerta1":

            if progreso["llave"]:
                escena = 2
                mensaje = "La puerta se abre lentamente..."
            else:
                mensaje = "La puerta está cerrada. Necesitas una llave."

            mostrar_escena()

        elif objeto == "puerta2":

            if progreso["cinta"]:
                escena = 3
                mensaje = "Llegas a una oficina abandonada."
            else:
                mensaje = "Primero debes revisar el teléfono."

            mostrar_escena()

        elif objeto == "puerta3":

            if progreso["tarjeta"]:
                escena = 4
                mensaje = "La tarjeta activa la puerta del laboratorio."
            else:
                mensaje = "Necesitas una tarjeta de acceso."

            mostrar_escena()

        elif objeto == "puerta5":

            if progreso["fragmento"]:
                escena = 6
                mensaje = "Has llegado al archivo de investigación."
            else:
                mensaje = "Algo parece faltar."

            mostrar_escena()

        elif objeto == "puerta6":

            if progreso["codigo_archivo"]:
                escena = 7
                mensaje = "Entras al centro de control."
            else:
                mensaje = "Debes encontrar la nota del archivo."

            mostrar_escena()

    # =====================================
    # CÓDIGO 333
    # =====================================

    def comprobar_codigo(campo):

        nonlocal escena, mensaje

        if campo.value.strip() == "333":
            escena = 8
            mensaje = "El sistema revela la última habitación..."
        else:
            mensaje = "Código incorrecto. Inténtalo nuevamente."

        mostrar_escena()

    # =====================================
    # FINALES
    # =====================================

    def final(texto, imagen_fondo):
        nonlocal vista_actual, final_texto_actual, final_imagen_actual
        vista_actual = "final"
        final_texto_actual = texto
        final_imagen_actual = imagen_fondo
        guardar_estado()

        fondo = ft.Container(
            expand=True,
            image=ft.DecorationImage(
                src=imagen_fondo,
                fit=ft.BoxFit.COVER
            ),
            ignore_interactions=True
        )

        contenido_final = ft.Container(
            left=20,
            right=20,
            top=0,
            bottom=0,
            alignment=ft.Alignment.CENTER,
            padding=30,
            content=ft.Column(
                controls=[
                    ft.Text(
                        "FIN DEL EXPERIMENTO",
                        size=27,
                        color=COLOR_PRINCIPAL,
                        weight=ft.FontWeight.BOLD,
                        text_align=ft.TextAlign.CENTER,
                        font_family="BebasNeue"
                    ),
                    ft.Text(
                        texto,
                        size=17,
                        color=COLOR_TEXTO,
                        text_align=ft.TextAlign.CENTER
                    ),
                    ft.Button(
                        "VOLVER AL MENÚ",
                        on_click=inicio,
                        style=estilo_boton()
                    )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=30,
                tight=True
            )
        )

        mostrar_stack([fondo, contenido_final])

    # =====================================
    # ZONAS INTERACTIVAS
    # =====================================

    def crear_zona(objeto, x, y, ancho, alto, escala, desplazamiento_x, desplazamiento_y):

        async def al_presionar(e):
            print("Objeto seleccionado:", objeto)

            try:
                await iniciar_musica()
            except Exception as error:
                print("Error con la música:", error)

            reproductor = sonidos.get(objeto)

            if reproductor:
                try:
                    await reproductor.play()
                except Exception as error:
                    print("Error con el sonido del objeto:", error)

            interactuar(objeto)

        izquierda = desplazamiento_x + (x * escala)
        arriba = desplazamiento_y + (y * escala)

        return ft.Container(
            left=izquierda,
            top=arriba,
            width=ancho * escala,
            height=alto * escala,
            bgcolor=COLOR_ZONAS if MOSTRAR_ZONAS else "#00000000",
            border=(
                ft.Border.all(2, COLOR_BORDE_ZONAS)
                if MOSTRAR_ZONAS
                else ft.Border.all(0, "#00000000")
            ),
            border_radius=5,
            alignment=ft.Alignment.CENTER,
            content=(
                ft.Text(
                    objeto.upper(),
                    size=10,
                    color=COLOR_TEXTO,
                    text_align=ft.TextAlign.CENTER
                )
                if MOSTRAR_ZONAS else None
            ),
            on_click=al_presionar
        )

    # =====================================
    # MOSTRAR HABITACIÓN
    # =====================================

    def mostrar_escena():
        nonlocal vista_actual
        vista_actual = "escena"
        guardar_estado()

        nombre, imagen = habitaciones[escena]

        # Escala y centra las zonas igual que el fondo (BoxFit.COVER).
        ancho_ventana = page.width or 900
        alto_ventana = page.height or 700

        escala = max(
            ancho_ventana / ANCHO_REFERENCIA,
            alto_ventana / ALTO_REFERENCIA
        )
        imagen_ancho = ANCHO_REFERENCIA * escala
        imagen_alto = ALTO_REFERENCIA * escala
        desplazamiento_x = (ancho_ventana - imagen_ancho) / 2
        desplazamiento_y = (alto_ventana - imagen_alto) / 2

        zonas = { 

            1: [ 

                ("escritorio", 680, 395, 150, 25), 

                ("computadora", 785, 290, 90, 70), 

                ("puerta1", 1050, 120, 250, 540) 

            ], 

            2: [ 

                ("telefono", 1095, 430, 100, 100), 

                ("puerta2", 650, 180, 55, 335) 

            ],  

            3: [ 

                ("documentos", 650, 430, 150, 100), 

                ("puerta3", 845, 130, 120, 290) 

            ], 

            4: [ 

                ("panel", 85, 205, 165, 225) 

            ], 

            5: [ 

                ("espejo", 1060, 90, 245, 375), 

                ("puerta5", 845, 110, 145, 355) 

            ], 

            6: [ 

                ("archivador", 625, 150, 310, 525), 

                ("puerta6", 130, 75, 175, 330) 

            ],  

            7: [ 

                ("monitor", 250, 225, 200, 180) 

            ], 

            8: [] 

        } 

        elementos = [

            # FONDO
            ft.Container(
                expand=True,
                image=ft.DecorationImage(
                    src=imagen,
                    fit=ft.BoxFit.COVER
                ),
                ignore_interactions=True
            )
        ]

        # OBJETOS INTERACTIVOS
        for objeto, x, y, ancho, alto in zonas[escena]:

            elementos.append(
                crear_zona(
                    objeto,
                    x,
                    y,
                    ancho,
                    alto,
                    escala,
                    desplazamiento_x,
                    desplazamiento_y
                )
            )

        # TÍTULO
        elementos.append(
            ft.Container(
                left=20,
                right=20,
                top=15,
                content=ft.Text(
                    nombre,
                    size=22,
                    color=COLOR_TEXTO,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                    font_family="Orbitron"
                )
            )
        )

        # CÓDIGO 333
        if escena == 7:

            campo333 = ft.TextField(
                label="Introduce el código",
                width=220,
                text_align=ft.TextAlign.CENTER
            )

            elementos.append(
                ft.Container(
                    left=0,
                    right=0,
                    bottom=100,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        controls=[
                            campo333,

                            ft.Button(
                                "CONFIRMAR",
                                on_click=lambda e: comprobar_codigo(campo333),
                                style=estilo_boton()
                            )
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=8,
                        tight=True
                    )
                )
            )

        # FINALES
        if escena == 8:

            elementos.append(
                ft.Container(
                    left=0,
                    right=0,
                    top=0,
                    bottom=0,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        controls=[
                            ft.Button(
                                "ESCAPAR",
                                width=250,
                                on_click=lambda e: final(
                                    "Logras salir del edificio, "
                                    "pero al mirar atrás, la puerta "
                                    "sigue teniendo el número 404.",
                                    FONDOS_FINALES["escapar"]
                                ),
                                style=estilo_boton()
                            ),

                            ft.Button(
                                content=ft.Row(
                                    controls=[
                                        ft.Text(
                                            "REEMPLAZAR AL SUJETO",
                                            text_align=ft.TextAlign.CENTER,
                                            expand=True
                                        )
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER
                                ),
                                width=250,
                                height=45,
                                on_click=lambda e: final(
                                    "Decides quedarte y convertirte "
                                    "en parte del experimento.",
                                    FONDOS_FINALES["reemplazar"]
                                ),
                                style=estilo_boton()
                            ),

                            ft.Button(
                                "REVELAR LA VERDAD",
                                width=250,
                                on_click=lambda e: final(
                                    "Detienes el experimento, "
                                    "pero nunca descubres qué había "
                                    "detrás de la habitación 404.",
                                    FONDOS_FINALES["verdad"]
                                ),
                                style=estilo_boton()
                            )
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                        tight=True
                    )
                )
            )

        # MENSAJE E INVENTARIO
        if escena != 8:

            elementos.append(
                ft.Container(
                    left=15,
                    right=15,
                    bottom=15,
                    padding=12,
                    bgcolor=COLOR_PANEL,
                    border_radius=12,
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                mensaje,
                                size=14,
                                color=COLOR_TEXTO,
                                text_align=ft.TextAlign.CENTER,
                                font_family="ShareTechMono"
                            ),

                            ft.Text(
                                "INVENTARIO: " + (
                                    ", ".join(inventario)
                                    if inventario else "Vacío"
                                ),
                                size=11,
                                color=COLOR_PRINCIPAL,
                                text_align=ft.TextAlign.CENTER,
                                font_family="Orbitron"
                            ),

                            ft.Button(
                                "MENÚ",
                                on_click=inicio,
                                style=estilo_boton()
                            )
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=8,
                        tight=True
                    )
                )
            )

        mostrar_stack(elementos)

    # =====================================
    # AJUSTAR OBJETOS AL REDIMENSIONAR
    # =====================================

    def al_redimensionar(e):
        if vista_actual == "escena":
            mostrar_escena()

    page.on_resize = al_redimensionar

    # =====================================
    # INICIAR / RECUPERAR LA ÚLTIMA PANTALLA
    # =====================================

    if vista_actual == "escena" and partida_iniciada:
        mostrar_escena()
    elif vista_actual == "detalle" and detalle_objeto_actual:
        mostrar_detalle(detalle_objeto_actual, detalle_texto_actual)
    elif vista_actual == "final" and final_imagen_actual:
        final(final_texto_actual, final_imagen_actual)
    else:
        inicio()


ft.run(main, assets_dir="assets")