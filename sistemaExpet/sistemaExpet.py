import reflex as rx
from .sistema_experto import SistemaExpertoGPU



class State(rx.State):
    uso: str = "gaming"
    presupuesto: str = "medio"
    resolucion: str = "1080p"
    recomendacion: str = ""
    regla_activada: str = ""
    hechos_activados: str = ""
    
    def obtener_recomendacion(self):
        # Crear instancia del sistema experto
        sistema_experto = SistemaExpertoGPU()
        
        # Obtener recomendación
        self.recomendacion = sistema_experto.obtener_recomendacion(
            self.uso, 
            self.presupuesto, 
            self.resolucion
        )
        
        # Obtener regla activada
        self.regla_activada = sistema_experto.obtener_regla_activada(
            self.uso, 
            self.presupuesto, 
            self.resolucion
        )

        # Obtener hechos activados
        self.hechos_activados = ""
        for hecho in sistema_experto.obtener_hechos_activados():
            self.hechos_activados += str(hecho) + " "
            print(self.hechos_activados)

def index():
    return rx.hstack(
        # Panel izquierdo: Formulario
        rx.vstack(
            rx.heading("Sistema Experto de Recomendación de Tarjetas Graficas", size="5", color="blue.600"),
            rx.text("Selecciona tus preferencias para obtener la mejor recomendación:", color="gray.600"),
            
            # Selector de uso
            rx.vstack(
                rx.text("¿Para que ambiente se va a usar la tarjeta grafica?: ", font_weight="bold", text_align="left"),
                rx.select(
                    ["gaming", "edicion-video", "IA"],
                    value=State.uso,
                    on_change=State.set_uso,
                    placeholder="Selecciona el tipo de uso",
                    width="100%",
                ),
                align="start",
                width="100%",
                spacing="2",
            ),
            
            # Selector de presupuesto
            rx.vstack(
                rx.text("Presupuesto:", font_weight="bold", text_align="left"),
                rx.select(
                    ["bajo", "medio", "alto"],
                    value=State.presupuesto,
                    on_change=State.set_presupuesto,
                    placeholder="Selecciona tu presupuesto",
                    width="100%",
                ),
                align="start",
                width="100%",
                spacing="2",
            ),
            
            # Selector de resolución (solo para gaming y edición)
            rx.cond(
                State.uso != "IA",
                rx.vstack(
                    rx.text("Resolución:", font_weight="bold", align="left"),
                    rx.select(
                        ["1080p", "2k", "4k"],
                        value=State.resolucion,
                        on_change=State.set_resolucion,
                        placeholder="Selecciona la resolución",
                        width="100%",
                    ),
                    align="start",
                    width="100%",
                    spacing="2",
                ),
                rx.box(),  # No mostrar selector de resolución para IA
            ),
            
            rx.button(
                "Obtener Recomendación",
                on_click=State.obtener_recomendacion,
                color_scheme="blue",
                size="4",
                width="100%",
                margin_top="1rem",
            ),
            
            spacing="4",
            padding="2rem",
            width="40%",
            bg="gray.50",
            border_radius="12px",
            box_shadow="lg",
        ),

        # Panel derecho: Resultados
        rx.box(
            rx.vstack(
                rx.heading("Recomendación del Sistema Experto", size="5", color="green.600"),
                
                rx.cond(
                    State.recomendacion != "",
                    rx.vstack(
                        rx.text("Basado en tus selecciones:", font_weight="bold", color="gray.700", text_align="left"),
                        rx.text(f"• Uso: {State.uso}", color="gray.600", text_align="left"),
                        rx.text(f"• Presupuesto: {State.presupuesto}", color="gray.600", text_align="left"),
                        rx.cond(
                            State.uso != "IA",
                            rx.text(f"• Resolución: {State.resolucion}", color="gray.600", text_align="left"),
                            rx.text("• IA/Data Science (resolución no aplica)", color="gray.600", text_align="left"),
                        ),
                        rx.divider(),
                        rx.box(
                            rx.text(
                                State.recomendacion,
                                font_size="1.2rem",
                                font_weight="bold",
                                color="green.700",
                                text_align="center",
                            ),
                            bg="green.50",
                            padding="1.5rem",
                            border_radius="8px",
                            border="2px solid",
                            border_color="green.200",
                            width="100%",
                        ),
                        
                        # Mostrar la regla CLIPS activada
                        rx.vstack(
                            rx.text("Regla CLIPS activada:", font_weight="bold", color="gray.700", text_align="left"),
                            rx.box(
                                rx.text(
                                    State.regla_activada,
                                    font_family="monospace",
                                    font_size="0.9rem",
                                    color="blue.700",
                                    text_align="center",
                                ),
                                bg="blue.50",
                                padding="1rem",
                                border_radius="6px",
                                border="1px solid",
                                border_color="blue.200",
                                width="100%",
                            ),
                            spacing="2",
                            align="start",
                            width="100%",
                        ),
                        
                        # Mostrar la hechos hechos_activados
                        rx.vstack(
                            rx.text("Hechos activados:", font_weight="bold", color="gray.700", text_align="left"),
                            rx.box(
                                rx.text(
                                    State.hechos_activados,
                                    font_family="monospace",
                                    font_size="0.9rem",
                                    color="blue.700",
                                    text_align="center",
                                ),
                                bg="blue.50",
                                padding="1rem",
                                border_radius="6px",
                                border="1px solid",
                                border_color="blue.200",
                                width="100%",
                            ),
                            spacing="2",
                            align="start",
                            width="100%",
                        ),

                        spacing="3",
                        align="start",
                        width="100%",
                    ),
                    rx.vstack(
                        rx.icon("info", size=3, color="blue.400"),
                        rx.text("Selecciona tus preferencias y haz clic en 'Obtener Recomendación' para ver la sugerencia del sistema experto.", 
                               text_align="center", color="gray.500"),
                        spacing="2",
                        align="center",
                        width="100%",
                        padding="2rem",
                    ),

                    
                ),
                
                align="start",
                width="100%",
            ),
            margin_top="2rem",
            padding="2rem",
            width="60%",
            bg="gray.50",
            border="1px solid",
            border_color="gray.200",
            border_radius="12px",
            height="fit-content",
            min_height="400px",
        ),
        spacing="6",
        align="start",
        padding="2rem",
        bg="gray.100",
        min_height="100vh",
    )


# Configuración de la app
app = rx.App()
app.add_page(index, title="Sistema Experto de Tarjetas Graficas")
