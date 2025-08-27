import reflex as rx
import clips


# Estado de la aplicación
class State(rx.State):
    nombre: str = ""
    mensaje: str = ""
    mensajes: list[str] = []

    def enviar_mensaje(self):
        if self.nombre.strip() and self.mensaje.strip():
            nuevo = f"{self.nombre}: {self.mensaje}"
            self.mensajes.append(nuevo)
            print(nuevo)  # Para la consola del servidor
            self.mensaje = ""  # limpiar campo


def index():

    return rx.hstack(
        # Panel izquierdo: Formulario
        rx.vstack(
            rx.heading("Formulario", size="5"),
            rx.input(
                placeholder="Nombre",
                value=State.nombre,
                on_change=State.set_nombre,
            ),
            rx.input(
                placeholder="Escribe un mensaje",
                value=State.mensaje,
                on_change=State.set_mensaje,
            ),
            rx.button("Enviar", on_click=State.enviar_mensaje),
            spacing="4",
            padding="4rem",
            width="40%",
        ),

        # Panel derecho: mensajes
        rx.box(
            rx.heading("Mensajes", size="5"),
            rx.vstack(
                rx.foreach(State.mensajes, lambda msg: rx.text(msg)),
                align="start",
            ),
            margin_top="4rem",
            padding="4rem",
            width="60%",
            border="1px solid gray",
            border_radius="8px",
            height="400px",
            overflow_y="auto",
        ),
        spacing="6",
        align="start",
        padding="6",
    )


# Configuración de la app
app = rx.App()
app.add_page(index, title="Formulario con panel de mensajes")
