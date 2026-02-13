import flet as ft

def main(page: ft.Page):
    mensagem = ft.Text("Escolha a opção correta!")
    resposta_correta ="Moda e Magia"

    def verificar_resposta(e):
        if e.control.content ==resposta_correta:
            mensagem.value = "Parabéns"
        else:
            mensagem.value = "Resposta_correta"
        page.update()

    page.title = " Game: Adivinhe o Filme "
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.bgcolor = "#ed98c8"

    page.add(
        ft.Column(
            controls=[
                ft.Text(
                    "Adivinhe o Filme da Barbie!",
                    size=24,
                    weight="bold"
                ),
                ft.Image(
                    src="images/barbie.jpg",
                    height=200
                ),
                ft.Row(
                    controls=[
                        ft.Button(
                            content="Rapunzel",
                            on_click=verificar_resposta,
                            color="white",
                            bgcolor="#87396a"
                        ),
                        ft.Button(
                            content="Moda e Magia",
                            on_click=verificar_resposta,
                            color="white",
                            bgcolor="#87396a"
                        ),
                        ft.Button(
                            content="Fairytopia",
                            on_click=verificar_resposta,
                            color="white",
                            bgcolor="#87396a"
                        ),
                    ],alignment=ft.MainAxisAlignment.CENTER

                ),
                mensagem

            ],horizontal_alignment=ft.CrossAxisAlignment.CENTER
        )
    )

ft.run(main)