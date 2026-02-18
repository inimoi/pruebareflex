"""Welcome to Reflex! This file outlines the steps to create a basic app."""

import reflex as rx

from rxconfig import config
from pruebadosuv.api.api import prueba
from pruebadosuv.api.api import fastapi_app


class State(rx.State):
    async def pruebafr(self):
        norm = await prueba()
        print(norm)


def index() -> rx.Component:
    # Welcome Page (Index)
    return rx.container(
        rx.color_mode.button(position="top-right"),
        rx.vstack(
            rx.heading("Welcome to Reflex!", size="9"),
            rx.text(
                "Get started by editing ",
                rx.code(f"{config.app_name}/{config.app_name}.py"),
                size="5",
            ),
            rx.button("Check out our docs!", on_click = State.pruebafr() ),
                                         
            spacing="5",
            justify="center",
            min_height="85vh",
        ),
    )


app = rx.App(api_transformer=fastapi_app)
app.add_page(index)

