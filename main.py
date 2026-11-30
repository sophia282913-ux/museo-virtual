
import flet as ft
from pathlib import Path

# =====================================================
# MUSEO VIRTUAL - CONFIGURACIÓN
# =====================================================

BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets"

FONDO = "#191416"
FONDO_SECUNDARIO = "#241B1E"
TARJETA = "#302529"
VINO = "#713342"
VINO_CLARO = "#914A5B"
DORADO = "#D7B77E"
MARFIL = "#F2E9E0"
GRIS = "#B9AAA9"
LINEA = "#59434A"


# =====================================================
# INFORMACIÓN DE LAS OBRAS
# =====================================================

obras = [
    {
        "titulo": "La Mona Lisa",
        "artista": "Leonardo da Vinci",
        "movimiento": "Renacimiento",
        "anio": "1503–1519",
        "tecnica": "Óleo sobre tabla",
        "imagen": "mona_lisa.jpg",
        "descripcion": "Uno de los retratos más reconocidos de la historia del arte. Su expresión enigmática, el paisaje del fondo y la técnica del sfumato la convierten en una obra extraordinaria.",
        "dato": "También es conocida como La Gioconda."
    },
    {
        "titulo": "La última cena",
        "artista": "Leonardo da Vinci",
        "movimiento": "Renacimiento",
        "anio": "1495–1498",
        "tecnica": "Pintura mural",
        "imagen": "ultima_cena.jpg",
        "descripcion": "Representa el momento en que Jesús anuncia a sus discípulos que uno de ellos lo traicionará.",
        "dato": "Se encuentra en el convento de Santa Maria delle Grazie, en Milán."
    },
    {
        "titulo": "La joven de la perla",
        "artista": "Johannes Vermeer",
        "movimiento": "Barroco",
        "anio": "1665",
        "tecnica": "Óleo sobre lienzo",
        "imagen": "joven_perla.jpg",
        "descripcion": "Un retrato conocido por la mirada de la joven, el fondo oscuro y el brillo de su pendiente.",
        "dato": "Es conocida popularmente como la Mona Lisa del norte."
    },
    {
        "titulo": "La noche estrellada",
        "artista": "Vincent van Gogh",
        "movimiento": "Postimpresionismo",
        "anio": "1889",
        "tecnica": "Óleo sobre lienzo",
        "imagen": "noche_estrellada.jpg",
        "descripcion": "Un paisaje nocturno lleno de movimiento, con un cielo de formas ondulantes y colores intensos.",
        "dato": "Van Gogh pintó esta obra durante su estancia en Saint-Rémy-de-Provence."
    },
    {
        "titulo": "Los girasoles",
        "artista": "Vincent van Gogh",
        "movimiento": "Postimpresionismo",
        "anio": "1888",
        "tecnica": "Óleo sobre lienzo",
        "imagen": "girasoles.jpg",
        "descripcion": "Una composición de girasoles que destaca por sus tonos amarillos y pinceladas expresivas.",
        "dato": "Van Gogh realizó varias versiones de esta serie."
    },
    {
        "titulo": "Impresión, sol naciente",
        "artista": "Claude Monet",
        "movimiento": "Impresionismo",
        "anio": "1872",
        "tecnica": "Óleo sobre lienzo",
        "imagen": "monet.jpg",
        "descripcion": "Representa un puerto al amanecer mediante pinceladas rápidas y efectos de luz y color.",
        "dato": "Esta pintura dio nombre al movimiento impresionista."
    },
    {
        "titulo": "Guernica",
        "artista": "Pablo Picasso",
        "movimiento": "Cubismo",
        "anio": "1937",
        "tecnica": "Óleo sobre lienzo",
        "imagen": "guernica.jpg",
        "descripcion": "Una obra que expresa el sufrimiento causado por la guerra mediante figuras fragmentadas y tonos monocromáticos.",
        "dato": "Fue creada como respuesta al bombardeo de la ciudad de Guernica."
    },
    {
        "titulo": "La persistencia de la memoria",
        "artista": "Salvador Dalí",
        "movimiento": "Surrealismo",
        "anio": "1931",
        "tecnica": "Óleo sobre lienzo",
        "imagen": "persistencia.jpg",
        "descripcion": "Presenta relojes blandos en un paisaje extraño y explora ideas relacionadas con el tiempo y los sueños.",
        "dato": "También es conocida como el cuadro de los relojes derretidos."
    }
]


# =====================================================
# APLICACIÓN
# =====================================================

def main(page: ft.Page):

    page.title = "Museo Virtual | Arte y Cultura"
    page.bgcolor = FONDO
    page.padding = 0
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = ft.ScrollMode.AUTO

    favoritos = []
    seccion_actual = "Inicio"
    texto_busqueda = ""
    movimiento_seleccionado = "Todos"
    solo_favoritos = False

    # -------------------------------------------------
    # FUNCIONES GENERALES
    # -------------------------------------------------

    def crear_imagen(nombre, ancho, alto, ajuste=ft.BoxFit.CONTAIN):

        ruta = ASSETS_DIR / nombre

        if ruta.exists():
            return ft.Image(
                src=nombre,
                width=ancho,
                height=alto,
                fit=ajuste
            )

        return ft.Container(
            width=ancho,
            height=alto,
            bgcolor="#403338",
            alignment=ft.Alignment.CENTER,
            content=ft.Text(
                "Falta el archivo:\n" + nombre,
                color=GRIS,
                size=11,
                text_align=ft.TextAlign.CENTER
            )
        )

    def titulo_seccion(etiqueta, titulo, descripcion):

        return ft.Column(
            spacing=8,
            controls=[
                ft.Text(
                    etiqueta.upper(),
                    color=DORADO,
                    size=11,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Text(
                    titulo,
                    color=MARFIL,
                    size=30,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Text(
                    descripcion,
                    color=GRIS,
                    size=14
                ),
                ft.Container(
                    width=75,
                    height=3,
                    bgcolor=VINO_CLARO,
                    margin=ft.Margin(top=8, bottom=12, left=0, right=0)
                )
            ]
        )

    # -------------------------------------------------
    # NAVEGACIÓN
    # -------------------------------------------------

    area_navegacion = ft.Row(
        controls=[],
        spacing=5,
        wrap=True
    )

    area_contenido = ft.Container(
        content=ft.Container()
    )

    def cambiar_seccion(nombre):

        nonlocal seccion_actual
        seccion_actual = nombre
        actualizar_interfaz()

    def crear_navegacion():

        area_navegacion.controls.clear()

        pestañas = [
            ("Inicio", "INICIO"),
            ("Exhibiciones", "EXHIBICIONES"),
            ("Colección", "COLECCIÓN"),
            ("Favoritos", "FAVORITOS"),
            ("Sobre el museo", "EL MUSEO")
        ]

        for nombre, etiqueta in pestañas:

            seleccionado = seccion_actual == nombre

            area_navegacion.controls.append(
                ft.Button(
                    etiqueta,
                    bgcolor=VINO if seleccionado else FONDO_SECUNDARIO,
                    color=DORADO if seleccionado else MARFIL,
                    on_click=lambda e, n=nombre: cambiar_seccion(n)
                )
            )

    # -------------------------------------------------
    # TARJETAS DE OBRAS
    # -------------------------------------------------

    def crear_tarjeta(obra, ancho=265):

        es_favorito = obra in favoritos

        return ft.Container(
            width=ancho,
            bgcolor=TARJETA,
            border_radius=12,
            padding=12,
            content=ft.Column(
                spacing=9,
                controls=[
                    ft.Container(
                        height=190,
                        bgcolor="#211A1D",
                        border_radius=8,
                        alignment=ft.Alignment.CENTER,
                        content=crear_imagen(
                            obra["imagen"],
                            ancho - 24,
                            190
                        )
                    ),
                    ft.Text(
                        obra["movimiento"].upper(),
                        color=DORADO,
                        size=10,
                        weight=ft.FontWeight.BOLD
                    ),
                    ft.Text(
                        obra["titulo"],
                        color=MARFIL,
                        size=18,
                        weight=ft.FontWeight.BOLD
                    ),
                    ft.Text(
                        obra["artista"],
                        color=GRIS,
                        size=13
                    ),
                    ft.Divider(color=LINEA),
                    ft.Row(
                        controls=[
                            ft.Button(
                                "Explorar obra",
                                bgcolor=VINO,
                                color=MARFIL,
                                on_click=lambda e, o=obra: mostrar_detalle(o)
                            ),
                            ft.IconButton(
                                icon=(
                                    ft.Icons.FAVORITE
                                    if es_favorito
                                    else ft.Icons.FAVORITE_BORDER
                                ),
                                icon_color=DORADO if es_favorito else GRIS,
                                tooltip="Guardar en favoritos",
                                on_click=lambda e, o=obra: cambiar_favorito(o)
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    )
                ]
            )
        )

    # -------------------------------------------------
    # FAVORITOS
    # -------------------------------------------------

    def cambiar_favorito(obra):

        if obra in favoritos:
            favoritos.remove(obra)
        else:
            favoritos.append(obra)

        actualizar_interfaz()

    # -------------------------------------------------
    # DETALLES DE UNA OBRA
    # -------------------------------------------------

    def mostrar_detalle(obra):

        nonlocal seccion_actual
        seccion_actual = "Detalle"

        contenido = ft.Column(
            spacing=18,
            controls=[
                ft.Button(
                    "← Volver a la colección",
                    bgcolor=VINO,
                    color=MARFIL,
                    on_click=lambda e: cambiar_seccion("Colección")
                ),
                titulo_seccion(
                    "Archivo artístico",
                    obra["titulo"],
                    obra["artista"]
                ),
                ft.Row(
                    wrap=True,
                    spacing=25,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        ft.Container(
                            width=430,
                            height=330,
                            bgcolor="#211A1D",
                            border_radius=12,
                            alignment=ft.Alignment.CENTER,
                            content=crear_imagen(
                                obra["imagen"],
                                420,
                                320
                            )
                        ),
                        ft.Container(
                            width=420,
                            padding=20,
                            bgcolor=TARJETA,
                            border_radius=12,
                            content=ft.Column(
                                spacing=13,
                                controls=[
                                    ft.Text(
                                        "FICHA DE LA OBRA",
                                        color=DORADO,
                                        size=12,
                                        weight=ft.FontWeight.BOLD
                                    ),
                                    ft.Text(
                                        obra["titulo"],
                                        color=MARFIL,
                                        size=24,
                                        weight=ft.FontWeight.BOLD
                                    ),
                                    ft.Text(
                                        obra["artista"],
                                        color=DORADO,
                                        size=16
                                    ),
                                    ft.Divider(color=LINEA),
                                    ft.Text("Movimiento: " + obra["movimiento"], color=MARFIL),
                                    ft.Text("Año: " + obra["anio"], color=MARFIL),
                                    ft.Text("Técnica: " + obra["tecnica"], color=MARFIL),
                                    ft.Divider(color=LINEA),
                                    ft.Text(
                                        "DESCRIPCIÓN",
                                        color=DORADO,
                                        size=11,
                                        weight=ft.FontWeight.BOLD
                                    ),
                                    ft.Text(obra["descripcion"], color=MARFIL),
                                    ft.Text(
                                        "DATO INTERESANTE",
                                        color=DORADO,
                                        size=11,
                                        weight=ft.FontWeight.BOLD
                                    ),
                                    ft.Text(obra["dato"], color=MARFIL),
                                    ft.Button(
                                        "♥  Añadir a favoritos" if obra not in favoritos else "♥  Quitar de favoritos",
                                        bgcolor=VINO,
                                        color=MARFIL,
                                        on_click=lambda e, o=obra: cambiar_favorito(o)
                                    )
                                ]
                            )
                        )
                    ]
                )
            ]
        )

        area_contenido.content = contenido
        crear_navegacion()
        page.update()

    # -------------------------------------------------
    # INICIO
    # -------------------------------------------------

    def vista_inicio():

        # La portada deja ver el fondo general del museo.
        # La Noche estrellada permanece solamente en la colección.
        fondo = ft.Container(
            width=1100,
            height=390,
            bgcolor="#55191416"
        )

        portada = ft.Container(
            width=1100,
            height=390,
            border_radius=14,
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            content=ft.Stack(
                controls=[
                    fondo,
                    ft.Container(
                        width=1100,
                        height=390,
                        bgcolor="#A51A1116",
                        padding=35,
                        alignment=ft.Alignment.CENTER_LEFT,
                        content=ft.Column(
                            alignment=ft.MainAxisAlignment.CENTER,
                            horizontal_alignment=ft.CrossAxisAlignment.START,
                            spacing=14,
                            controls=[
                                ft.Text(
                                    "UNA EXPERIENCIA CULTURAL",
                                    color=DORADO,
                                    size=12,
                                    weight=ft.FontWeight.BOLD
                                ),
                                ft.Text(
                                    "El arte merece\nser descubierto.",
                                    color=MARFIL,
                                    size=39,
                                    weight=ft.FontWeight.BOLD
                                ),
                                ft.Container(
                                    width=450,
                                    content=ft.Text(
                                        "Un recorrido por las obras, los artistas y los movimientos que transformaron la historia.",
                                        color=MARFIL,
                                        size=15
                                    )
                                ),
                                ft.Button(
                                    "DESCUBRIR EL MUSEO  →",
                                    bgcolor=VINO,
                                    color=MARFIL,
                                    on_click=lambda e: cambiar_seccion("Colección")
                                )
                            ]
                        )
                    )
                ]
            )
        )

        obras_destacadas = [
            obras[3],
            obras[0],
            obras[6]
        ]

        return ft.Column(
            spacing=28,
            controls=[
                portada,
                titulo_seccion(
                    "Una selección especial",
                    "Obras destacadas",
                    "Algunas de las piezas que forman parte de nuestra colección."
                ),
                ft.Row(
                    wrap=True,
                    spacing=16,
                    run_spacing=16,
                    controls=[
                        crear_tarjeta(obra, 265)
                        for obra in obras_destacadas
                    ]
                ),
                ft.Container(
                    bgcolor=FONDO_SECUNDARIO,
                    border=ft.Border.all(1, LINEA),
                    border_radius=12,
                    padding=24,
                    content=ft.Row(
                        wrap=True,
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=5,
                                controls=[
                                    ft.Text(
                                        "EXPLORA NUESTRA COLECCIÓN",
                                        color=DORADO,
                                        size=11,
                                        weight=ft.FontWeight.BOLD
                                    ),
                                    ft.Text(
                                        "Ocho obras. Siglos de historia.",
                                        color=MARFIL,
                                        size=21,
                                        weight=ft.FontWeight.BOLD
                                    )
                                ]
                            ),
                            ft.Button(
                                "VER TODAS LAS OBRAS",
                                bgcolor=VINO,
                                color=MARFIL,
                                on_click=lambda e: cambiar_seccion("Colección")
                            )
                        ]
                    )
                )
            ]
        )

    # -------------------------------------------------
    # EXHIBICIONES
    # -------------------------------------------------

    def vista_exhibiciones():

        bloques = []

        for i, obra in enumerate(obras):

            ancho = 520 if i in [0, 3, 6] else 265

            bloques.append(
                ft.Container(
                    width=ancho,
                    height=330,
                    bgcolor=TARJETA,
                    border_radius=12,
                    clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                    content=ft.Stack(
                        controls=[
                            crear_imagen(
                                obra["imagen"],
                                ancho,
                                330,
                                ft.BoxFit.COVER
                            ),
                            ft.Container(
                                width=ancho,
                                height=330,
                                bgcolor="#99170F12",
                                padding=18,
                                alignment=ft.Alignment.BOTTOM_LEFT,
                                content=ft.Column(
                                    alignment=ft.MainAxisAlignment.END,
                                    horizontal_alignment=ft.CrossAxisAlignment.START,
                                    spacing=7,
                                    controls=[
                                        ft.Text(
                                            obra["movimiento"].upper(),
                                            color=DORADO,
                                            size=10,
                                            weight=ft.FontWeight.BOLD
                                        ),
                                        ft.Text(
                                            obra["titulo"],
                                            color=MARFIL,
                                            size=21,
                                            weight=ft.FontWeight.BOLD
                                        ),
                                        ft.Text(
                                            obra["artista"],
                                            color=MARFIL,
                                            size=13
                                        ),
                                        ft.Button(
                                            "VER EXPOSICIÓN",
                                            bgcolor=VINO,
                                            color=MARFIL,
                                            on_click=lambda e, o=obra: mostrar_detalle(o)
                                        )
                                    ]
                                )
                            )
                        ]
                    )
                )
            )

        return ft.Column(
            spacing=22,
            controls=[
                titulo_seccion(
                    "Galería de exposiciones",
                    "El arte en distintas épocas",
                    "Recorre una selección de obras que representan diferentes estilos y formas de expresión."
                ),
                ft.Row(
                    controls=bloques,
                    wrap=True,
                    spacing=15,
                    run_spacing=15
                )
            ]
        )

    # -------------------------------------------------
    # COLECCIÓN
    # -------------------------------------------------

    def vista_coleccion():

        busqueda = ft.TextField(
            value=texto_busqueda,
            hint_text="Buscar obra o artista...",
            width=350,
            height=50,
            bgcolor=TARJETA,
            color=MARFIL,
            border_color=LINEA,
            border_radius=8
        )

        filtro = ft.Dropdown(
            label="Movimiento artístico",
            value=movimiento_seleccionado,
            width=250,
            height=50,
            bgcolor=TARJETA,
            border_color=LINEA,
            options=[
                ft.DropdownOption(key="Todos", text="Todos"),
                ft.DropdownOption(key="Renacimiento", text="Renacimiento"),
                ft.DropdownOption(key="Barroco", text="Barroco"),
                ft.DropdownOption(key="Postimpresionismo", text="Postimpresionismo"),
                ft.DropdownOption(key="Impresionismo", text="Impresionismo"),
                ft.DropdownOption(key="Cubismo", text="Cubismo"),
                ft.DropdownOption(key="Surrealismo", text="Surrealismo")
            ]
        )

        check = ft.Checkbox(
            label="Mostrar solamente mis favoritos",
            value=solo_favoritos,
            active_color=VINO
        )

        resultados = []

        for obra in obras:

            coincide_texto = (
                texto_busqueda.lower() in obra["titulo"].lower()
                or texto_busqueda.lower() in obra["artista"].lower()
            )

            coincide_movimiento = (
                movimiento_seleccionado == "Todos"
                or movimiento_seleccionado == obra["movimiento"]
            )

            coincide_favoritos = (
                not solo_favoritos
                or obra in favoritos
            )

            if coincide_texto and coincide_movimiento and coincide_favoritos:
                resultados.append(obra)

        galeria = ft.Row(
            wrap=True,
            spacing=16,
            run_spacing=16,
            controls=[
                crear_tarjeta(obra, 265)
                for obra in resultados
            ]
        )

        if not resultados:
            galeria.controls.append(
                ft.Text(
                    "No encontramos obras con esos criterios.",
                    color=GRIS
                )
            )

        contador = ft.Text(
            f"{len(resultados)} obras encontradas",
            color=DORADO,
            size=13
        )

        def aplicar_busqueda(e):

            nonlocal texto_busqueda
            texto_busqueda = busqueda.value or ""
            cambiar_seccion("Colección")

        def aplicar_filtro(e):

            nonlocal movimiento_seleccionado
            movimiento_seleccionado = filtro.value or "Todos"
            cambiar_seccion("Colección")

        def aplicar_favoritos(e):

            nonlocal solo_favoritos
            solo_favoritos = check.value
            cambiar_seccion("Colección")

        busqueda.on_change = aplicar_busqueda
        filtro.on_select = aplicar_filtro
        check.on_change = aplicar_favoritos

        return ft.Column(
            spacing=20,
            controls=[
                titulo_seccion(
                    "Archivo artístico",
                    "Nuestra colección",
                    "Explora las obras y descubre sus historias."
                ),
                ft.Row(
                    wrap=True,
                    spacing=12,
                    controls=[busqueda, filtro]
                ),
                check,
                contador,
                galeria
            ]
        )

    # -------------------------------------------------
    # FAVORITOS
    # -------------------------------------------------

    def vista_favoritos():

        tarjetas = ft.Row(
            wrap=True,
            spacing=16,
            run_spacing=16,
            controls=[
                crear_tarjeta(obra, 265)
                for obra in favoritos
            ]
        )

        if not favoritos:
            tarjetas.controls.append(
                ft.Container(
                    bgcolor=TARJETA,
                    padding=25,
                    border_radius=12,
                    content=ft.Column(
                        spacing=10,
                        controls=[
                            ft.Text(
                                "♡",
                                color=DORADO,
                                size=42
                            ),
                            ft.Text(
                                "Tu colección personal está vacía.",
                                color=MARFIL,
                                size=18,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                "Guarda las obras que más te gusten para encontrarlas aquí.",
                                color=GRIS,
                                size=13
                            ),
                            ft.Button(
                                "EXPLORAR COLECCIÓN",
                                bgcolor=VINO,
                                color=MARFIL,
                                on_click=lambda e: cambiar_seccion("Colección")
                            )
                        ]
                    )
                )
            )

        return ft.Column(
            spacing=22,
            controls=[
                titulo_seccion(
                    "Tu espacio personal",
                    "Mis favoritos",
                    "Las obras que has elegido guardar."
                ),
                ft.Text(
                    f"{len(favoritos)} obras guardadas",
                    color=DORADO,
                    size=13
                ),
                tarjetas
            ]
        )

    # -------------------------------------------------
    # SOBRE EL MUSEO
    # -------------------------------------------------

    def vista_museo():

        return ft.Column(
            spacing=22,
            controls=[
                titulo_seccion(
                    "Nuestra identidad",
                    "Sobre el museo",
                    "Un espacio digital dedicado al arte y la cultura."
                ),
                ft.Container(
                    bgcolor=TARJETA,
                    border_radius=14,
                    padding=25,
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Text(
                                "MUSEO VIRTUAL",
                                color=DORADO,
                                size=13,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                "El arte conecta épocas, culturas y personas.",
                                color=MARFIL,
                                size=27,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                "Este museo virtual es un espacio educativo creado para explorar algunas de las obras más reconocidas de la historia del arte. A través de sus exposiciones, busca acercar a los visitantes a diferentes artistas, movimientos y formas de expresión.",
                                color=MARFIL,
                                size=15
                            ),
                            ft.Divider(color=LINEA),
                            ft.Text(
                                "NUESTRO PROPÓSITO",
                                color=DORADO,
                                size=12,
                                weight=ft.FontWeight.BOLD
                            ),
                            ft.Text(
                                "Promover el interés por el arte, facilitar el aprendizaje y permitir que cualquier visitante descubra el contexto y la historia detrás de cada obra.",
                                color=MARFIL,
                                size=14
                            ),
                            ft.Text(
                                "Una experiencia para observar, aprender y apreciar.",
                                color=DORADO,
                                size=16,
                                italic=True
                            )
                        ]
                    )
                ),
                ft.Row(
                    wrap=True,
                    spacing=15,
                    controls=[
                        ft.Container(
                            width=250,
                            bgcolor=FONDO_SECUNDARIO,
                            padding=20,
                            border=ft.Border.all(1, LINEA),
                            border_radius=10,
                            content=ft.Column(
                                controls=[
                                    ft.Text("08", color=DORADO, size=32, weight=ft.FontWeight.BOLD),
                                    ft.Text("Obras en la colección", color=MARFIL)
                                ]
                            )
                        ),
                        ft.Container(
                            width=250,
                            bgcolor=FONDO_SECUNDARIO,
                            padding=20,
                            border=ft.Border.all(1, LINEA),
                            border_radius=10,
                            content=ft.Column(
                                controls=[
                                    ft.Text("06", color=DORADO, size=32, weight=ft.FontWeight.BOLD),
                                    ft.Text("Movimientos artísticos", color=MARFIL)
                                ]
                            )
                        )
                    ]
                )
            ]
        )

    # -------------------------------------------------
    # ACTUALIZAR LA PANTALLA
    # -------------------------------------------------

    def actualizar_interfaz():

        crear_navegacion()

        if seccion_actual == "Inicio":
            area_contenido.content = vista_inicio()

        elif seccion_actual == "Exhibiciones":
            area_contenido.content = vista_exhibiciones()

        elif seccion_actual == "Colección":
            area_contenido.content = vista_coleccion()

        elif seccion_actual == "Favoritos":
            area_contenido.content = vista_favoritos()

        elif seccion_actual == "Sobre el museo":
            area_contenido.content = vista_museo()

        page.update()

    # -------------------------------------------------
    # ESTRUCTURA GENERAL
    # -------------------------------------------------

    cabecera = ft.Container(
        bgcolor=FONDO_SECUNDARIO,
        padding=ft.Padding(left=25, right=25, top=18, bottom=18),
        border=ft.Border.only(bottom=ft.BorderSide(1, LINEA)),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            wrap=True,
            controls=[
                ft.Column(
                    spacing=2,
                    controls=[
                        ft.Text(
                            "MUSEO",
                            color=DORADO,
                            size=22,
                            weight=ft.FontWeight.BOLD
                        ),
                        ft.Text(
                            "GALERÍA DIGITAL DE ARTE",
                            color=GRIS,
                            size=9
                        )
                    ]
                ),
                area_navegacion
            ]
        )
    )

    pie = ft.Container(
        padding=22,
        alignment=ft.Alignment.CENTER,
        border=ft.Border.only(top=ft.BorderSide(1, LINEA)),
        content=ft.Text(
            "MUSEO VIRTUAL  •  ARTE, HISTORIA Y CULTURA",
            color=GRIS,
            size=10,
            text_align=ft.TextAlign.CENTER
        )
    )

    cuerpo = ft.Container(
        width=1150,
        padding=ft.Padding(left=25, right=25, top=25, bottom=35),
        content=area_contenido
    )

    # Todo el contenido se coloca delante de la imagen de fondo.
    contenido_pagina = ft.Column(
        expand=True,
        spacing=0,
        controls=[
            cabecera,
            ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[cuerpo]
            ),
            pie
        ]
    )

    page.add(
        ft.Stack(
            expand=True,
            controls=[
                # Imagen independiente del interior del museo.
                ft.Image(
                    src="fondo_museo.png",
                    expand=True,
                    fit=ft.BoxFit.COVER
                ),
                # Oscurece ligeramente la imagen para que el texto se lea.
                ft.Container(
                    expand=True,
                    bgcolor="#99110B0D"
                ),
                # Menús, secciones, obras y botones reales.
                contenido_pagina
            ]
        )
    )

    actualizar_interfaz()


ft.run(main, assets_dir="assets")
