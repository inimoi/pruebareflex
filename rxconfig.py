import reflex as rx

config = rx.Config(
    app_name="pruebadosuv",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)