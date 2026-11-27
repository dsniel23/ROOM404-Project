
import flet as ft


def main(page: ft.Page):

    # =====================================
    # CONFIGURACIÓN
    # =====================================

    page.title = "ROOM 404"
    page.theme_mode = ft.ThemeMode.DARK
    page.padding = 0
    page.spacing = 0
    page.bgcolor = "#100D18"

    page.window.width = 900
    page.window.height = 700

    # =====================================
    # VARIABLES
    # =====================================

    escena = 1
    mensaje = "Despiertas en una habitación desconocida..."
    partida_iniciada = False
    inventario = []

    progreso = {
        "llave": False,
        "cinta": False,
        "tarjeta": False,
        "fragmento": False,
        "codigo_archivo": False
    }

    # =====================================
    # IMÁGENES
    # =====================================

    habitaciones = {
    1: ("HABITACIÓN 01", "Despertar.jpg"),
    2: ("EL PASILLO", "Pasillo.jpg"),
    3: ("LA OFICINA", "Oficina.jpg"),
    4: ("EL LABORATORIO", "Laboratorio.jpg"),
    5: ("LA HABITACIÓN IMPOSIBLE", "imposible.jpg"),
    6: ("EL ARCHIVO", "archivo.jpg"),
    7: ("CONTROL CENTRAL", "control.jpg"),
    8: ("ROOM 404", "room404.jpg")
}

    detalles = {
    "escritorio": "Escritorio.jpg",
    "computadora": "Computadora.jpg",
    "telefono": "Telefono.jpg",
    "documentos": "Documentos.jpg",
    "panel": "panel.jpg",
    "espejo": "espejo.jpg",
    "archivador": "archivador.jpg",
    "monitor": "monitor.jpg"
}

    # =====================================
    # ESTILO
    # =====================================

    def estilo_boton():
        return ft.ButtonStyle(
            bgcolor="#64428C00",
            color="#FFFFFF"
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

        botones = ft.Column(
            controls=[
                *(
                    [
                        ft.Text(
                            aviso,
                            color="#FFFFFF",
                            size=14,
                            text_align=ft.TextAlign.CENTER
                        )
                    ] if aviso else []
                ),

                ft.Button(
                    "NUEVA PARTIDA",
                    width=240,
                    height=50,
                    on_click=nueva_partida,
                    style=estilo_boton()
                ),

                ft.Button(
                    "CONTINUAR",
                    width=240,
                    height=50,
                    on_click=continuar,
                    style=estilo_boton()
                ),

                ft.Button(
                    "SALIR",
                    width=240,
                    height=50,
                    on_click=lambda e: page.window.close(),
                    style=estilo_boton()
                )
            ],
            spacing=12,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            tight=True
        )

        mostrar_stack([
            ft.Container(
                expand=True,
                image=ft.DecorationImage(
                    src="MenudeInicio.jpg",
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

    def nueva_partida(e=None):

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

    # =====================================
    # CONTINUAR
    # =====================================

    def continuar(e=None):

        if partida_iniciada:
            mostrar_escena()
        else:
            mostrar_menu("Todavía no has iniciado una partida.")

    # =====================================
    # OPCIONES
    # =====================================

    def opciones(e=None):

        page.clean()

        page.add(
            ft.Container(
                expand=True,
                bgcolor="#100D18",
                alignment=ft.Alignment.CENTER,
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "OPCIONES",
                            size=30,
                            color="#B58AFF"
                        ),

                        ft.Button(
                            "VOLVER",
                            on_click=inicio,
                            style=estilo_boton()
                        )
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=25
                )
            )
        )

        page.update()

    # =====================================
    # DETALLE DE OBJETOS
    # =====================================

    def mostrar_detalle(objeto, texto):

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
                color="#FFFFFF",
                text_align=ft.TextAlign.CENTER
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
                "VOLVER A LA HABITACIÓN",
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
                color="#FFFFFF",
                weight=ft.FontWeight.BOLD,
                text_align=ft.TextAlign.CENTER
            )
        )

        capa_botones = ft.Container(
            left=20,
            right=20,
            bottom=25,
            padding=15,
            bgcolor="#DD100D18",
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

    def final(texto):

        page.clean()

        page.add(
            ft.Container(
                expand=True,
                bgcolor="#100D18",
                alignment=ft.Alignment.CENTER,
                padding=30,
                content=ft.Column(
                    controls=[
                        ft.Text(
                            "FIN DEL EXPERIMENTO",
                            size=27,
                            color="#B58AFF",
                            weight=ft.FontWeight.BOLD
                        ),

                        ft.Text(
                            texto,
                            size=17,
                            color="#FFFFFF",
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
                    spacing=30
                )
            )
        )

        page.update()

    # =====================================
    # ZONAS INTERACTIVAS
    # =====================================

    def crear_zona(objeto, x, y, ancho, alto):

        def al_presionar(e):
            print("Objeto seleccionado:", objeto)
            interactuar(objeto)

        return ft.Container(
            left=x,
            top=y,
            width=ancho,
            height=alto,
            bgcolor="#554A2870",
            border=ft.Border.all(2, "#B58AFF"),
            border_radius=5,
            alignment=ft.Alignment.CENTER,
            content=ft.Text(
                objeto.upper(),
                size=10,
                color="#FFFFFF",
                text_align=ft.TextAlign.CENTER
            ),
            on_click=al_presionar
        )

    # =====================================
    # MOSTRAR HABITACIÓN
    # =====================================

    def mostrar_escena():

        nombre, imagen = habitaciones[escena]

        zonas = {

            1: [
                ("escritorio", 685, 395, 150, 25),
                ("computadora", 280, 130, 120, 100),
                ("puerta1", 650, 120, 100, 220)
            ],

            2: [
                ("telefono", 180, 230, 100, 100),
                ("puerta2", 650, 100, 100, 230)
            ],

            3: [
                ("documentos", 250, 230, 150, 100),
                ("puerta3", 650, 100, 100, 230)
            ],

            4: [
                ("panel", 330, 140, 150, 150)
            ],

            5: [
                ("espejo", 300, 100, 180, 230),
                ("puerta5", 650, 100, 100, 230)
            ],

            6: [
                ("archivador", 250, 150, 180, 180),
                ("puerta6", 650, 100, 100, 230)
            ],

            7: [
                ("monitor", 250, 100, 200, 180)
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
                    alto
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
                    color="#FFFFFF",
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER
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
                                    "sigue teniendo el número 404."
                                ),
                                style=estilo_boton()
                            ),

                            ft.Button(
                                "REEMPLAZAR AL SUJETO",
                                width=250,
                                on_click=lambda e: final(
                                    "Decides quedarte y convertirte "
                                    "en parte del experimento."
                                ),
                                style=estilo_boton()
                            ),

                            ft.Button(
                                "REVELAR LA VERDAD",
                                width=250,
                                on_click=lambda e: final(
                                    "Detienes el experimento, "
                                    "pero nunca descubres qué había "
                                    "detrás de la habitación 404."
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
                    bgcolor="#DD100D18",
                    border_radius=12,
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                mensaje,
                                size=14,
                                color="#FFFFFF",
                                text_align=ft.TextAlign.CENTER
                            ),

                            ft.Text(
                                "INVENTARIO: " + (
                                    ", ".join(inventario)
                                    if inventario else "Vacío"
                                ),
                                size=11,
                                color="#C9B5FF",
                                text_align=ft.TextAlign.CENTER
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
    # INICIAR
    # =====================================

    inicio()


ft.run(main, assets_dir="assets")

