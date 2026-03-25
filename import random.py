import random
import time
from playwright.sync_api import sync_playwright

FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSdCCqEaQYC1CZqJmFzHKQ7nvZp2degdbvUwaV2Ql1TpZBVeLQ/viewform"

respuestas_felicidad = [
    "Estar tranquilo",
    "Lograr mis metas",
    "Salud para mi familia",
    "Viajar mucho",
    "Paz mental",
    "Pasar tiempo con las personas que quiero",
    "Tener estabilidad emocional",
    "Sentirme realizado con lo que hago",
    "Vivir sin tanto estrés",
    "Tener seguridad económica",
    "Aprender cosas nuevas",
    "Tener equilibrio entre trabajo y vida personal",
    "Sentirme orgulloso de mis logros",
    "Ayudar a otras personas",
    "Disfrutar los pequeños momentos de la vida",
    "Tener libertad para decidir mi camino",
    "Cuidar mi salud física y mental",
    "Construir un buen futuro",
    "Tener tiempo para mis hobbies",
    "Sentirme en paz conmigo mismo",
    "Viajes",
    "Tecnología"
]

respuestas_genz = [
    "Es muy digital",
    "Depende de redes sociales",
    "Buscan autenticidad",
    "Inmediatez",
    "Salud mental primero",
    "Valoran mucho la libertad personal",
    "Están muy conectados con la tecnología",
    "Prefieren experiencias sobre cosas materiales",
    "Les importa mucho la identidad personal",
    "Tienden a cuestionar más las normas tradicionales",
    "Son muy creativos en redes sociales",
    "Buscan trabajos con propósito",
    "Les preocupa mucho el bienestar emocional",
    "Consumen contenido corto y rápido",
    "Están muy influenciados por internet",
    "Tienen una mentalidad más abierta",
    "Se adaptan rápido a los cambios tecnológicos",
    "Les gusta expresarse libremente",
    "Son más conscientes de temas sociales",
    "Valoran mucho la autenticidad de las marcas",
    "Viajes",
    "Tecnología"
]

respuestas_que_cosas = [
     "Comida rica",
    "Ropa nueva",
    "Escuchar música",
    "Videojuegos",
    "Dulces",
    "Salir con amigos",
    "Viajar",
    "Ver series o películas",
    "Comprar gadgets o tecnología",
    "Ir a conciertos",
    "Probar restaurantes nuevos",
    "Hacer deporte",
    "Comprar cosas online",
    "Ir al cine",
    "Escuchar podcasts",
    "Tomar café en lugares agradables",
    "Pasar tiempo en redes sociales",
    "Jugar con amigos",
    "Leer libros interesantes",
    "Descubrir lugares nuevos",
    "Ir a eventos o festivales",
    "Viajes",
    "Tecnología"
]

opciones_consumo = [
    
    "Redes sociales",
    "Entretenimiento",
    "Compras",
    "Comida o bebida",
    "Relaciones",
    "Tiempo libre / ocio",
    "Logros personales"
]



def ejecutar_bot():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False, slow_mo=300)
        page = browser.new_page()

        for i in range(3):

            try:

                print(f" Envío #{i+1}")

                page.goto(FORM_URL)
                page.wait_for_load_state("domcontentloaded")

                # P1 CHECKBOX
                seleccion = random.sample(opciones_consumo, random.randint(1, 3))

                for opcion in seleccion:
                    page.get_by_label(opcion).click()

                time.sleep(0.5)

                # P2
                page.locator("textarea").nth(0).fill(random.choice(respuestas_felicidad))

                # RADIOS
                radios = page.locator("div[role='radiogroup']")

                radios.nth(0).locator("div[role='radio']").nth(random.randint(0,2)).click()
                radios.nth(1).locator("div[role='radio']").nth(random.randint(0,3)).click()

                # P5
                page.locator("textarea").nth(1).fill(random.choice(respuestas_genz))

                # P6
                radios.nth(2).locator("div[role='radio']").nth(random.randint(0,2)).click()

                # P7
                page.locator("textarea").nth(2).fill(random.choice(respuestas_que_cosas))

                time.sleep(0.5)

                # BOTON ENVIAR (selector que sí funciona)
                boton = page.locator("div[role='button']:has-text('Enviar')").last
                boton.click()

                page.wait_for_url("**/formResponse")

                print("Respuesta enviada")

                time.sleep(2)

            except Exception as e:

                print("Error:", e)

        browser.close()


if __name__ == "__main__":
    ejecutar_bot()