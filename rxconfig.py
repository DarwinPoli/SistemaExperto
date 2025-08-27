import reflex as rx

config = rx.Config(
    app_name="sistemaExpet",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ],
)