import flet as ft
import datetime 

def main(page: ft.Page):
    page.title = "Gestor de Eventos"
    page.bgcolor = ft.Colors.PURPLE
    page.scroll = "adaptive"
    page.padding = 20

    #una imagen para que se vea bien pro :3
    imagen = ft.Image(
        src="https://imgs.search.brave.com/UhsZ9-jNQWI3gZKMYBGM4-PWsQxP2LuenhKIocudJj0/rs:fit:500:0:1:0/g:ce/aHR0cHM6Ly9pLnBp/bmltZy5jb20vb3Jp/Z2luYWxzLzQ2L2M0/LzhlLzQ2YzQ4ZWE0/MWNiMmUxZTk3YzE1/ZTE1OWRiNzc4OTk4/LmpwZw",
        width=250,
        height=250,
        border_radius=25,
    )
    fecha_seleccionada = ft.Text("fecha no seleccionada")

    def cambiar_fecha(e):
        if date_picker.value:
            fecha_seleccionada.value =(
            f"fecha: {date_picker.value.strftime('%d/%m/%Y')}"
            )
        page.update()

    date_picker = ft.DatePicker(
        first_date=datetime.datetime(2020, 1, 1),
        last_date=datetime.datetime(2030, 12, 31),
        on_change=cambiar_fecha
    )

    page.overlay.append(date_picker)

    def abrir_datapicker(e):
        date_picker.open = True
        page.update()
    
    boton_fecha = ft.ElevatedButton(
        content=ft.Text("seleccionar fecha"),
        on_click=abrir_datapicker,
    )

    #aqui puse pues el texto del titulo 
    titulo = ft.Text(
        "Registro de Eventos",
        size=32,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE_700
    )
    #aqui uno escribe el nombre del evento
    nombre_evento = ft.TextField(
        label="Nombre del evento",
        hint_text="Ingrese el nombre del evento"
    )
    
    #lista desplegable para tipo de evento
    tipo_evento = ft.Dropdown(
        label="Tipo de evento",
        options=[
            ft.dropdown.Option("Conferencia"),
            ft.dropdown.Option("Taller"),
            ft.dropdown.Option("Reunión")
        ],
        value="Conferencia"
    )
    
    #radioGroup para que elijan si se realizará de forma presencial o virtual
    modalidad = ft.RadioGroup(
        content=ft.Column([
            ft.Radio(value="Presencial", label="Presencial"),
            ft.Radio(value="Virtual", label="Virtual")
        ]),
        value="Presencial"
    )
    
    modalidad_label = ft.Text("Modalidad:", size=16, weight=ft.FontWeight.W_500)
    
    #aqui una checkbox para inscripcion previa :3
    inscripcion = ft.Checkbox(
        label="¿Requiere inscripcion previa?",
        value=False
    )
    
    #slider para duracion de las horas
    duracion = ft.Slider(
        min=1,
        max=8,
        divisions=7,
        label="{value} horas",
    )
    
    duracion_label = ft.Text("Duración estimada en horas:", size=16, weight=ft.FontWeight.W_500)
    
    #un text general para mostrar el resumen
    resumen_text = ft.Text(
        "",
        size=16,
        weight=ft.FontWeight.NORMAL,
        color=ft.Colors.BLACK87
    )
    
    #un text para mensajes de error
    error_text = ft.Text(
        "",
        size=14,
        color=ft.Colors.RED_700,
        weight=ft.FontWeight.BOLD
    )
    
    #usamos un def para mostrar el resumen donde el texto que pusimos arriba y tambien para poder poner el de error, la verdad aqui me costo mucho hacerlo asi que al final le pedi a una ia que me ayudara a hacerlo por que no me salia bien pipipi
    def mostrar_resumen(e):
    #validación: verificar que el nombre no esté vacio
        if not nombre_evento.value or nombre_evento.value.strip() == "":
            error_text.value = "⚠️ Error: El nombre esta vacío"
            resumen_text.value = ""
        else:
            error_text.value = ""
            inscripcion_texto = "Sí" if inscripcion.value else "No"
            resumen_text.value = f"""📋 RESUMEN DEL EVENTO :3

• Nombre: {nombre_evento.value}
• Tipo: {tipo_evento.value}
• Modalidad: {modalidad.value}
• Inscripción previa: {inscripcion_texto}
• {(fecha_seleccionada.value)}
• Duración: {int(duracion.value)} horas"""

        
        page.update()
    
    #boton para mostrar resumen
    boton_resumen = ft.ElevatedButton(
        content=ft.Text("Mostrar resumen"),
        on_click=mostrar_resumen,
        bgcolor=ft.Colors.BLUE_700,
        color=ft.Colors.WHITE
    )
    
    #organizar controles en la página en una columna para que tenga un diseño vertical o un orden
    page.add(
        ft.Column([
            titulo,
            imagen,
            ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
            nombre_evento,
            tipo_evento,
            modalidad_label,
            modalidad,
            inscripcion,
            duracion_label,
            duracion,
            boton_fecha,
            fecha_seleccionada,
            ft.Row([boton_resumen], alignment=ft.MainAxisAlignment.CENTER),
            ft.Divider(height=30, thickness=2),
            error_text,
            resumen_text
        ],
        spacing=15
        )
    )

ft.app(target=main)
