import json
import requests

from pywebio import start_server
from pywebio.output import put_html, put_text, put_buttons, style
from pywebio.session import hold

def get_fun_fact(_):
    put_html("<hr>")

    url = "https://uselessfacts.jsph.pl/random.json?language=en"

    response = requests.get(url)
    data = response.json()

    fact = data["text"]

    style(put_text(fact), "color:blue; font-size:20px")

def main():
    put_html(
        """
        <h2>
        <img src="https://media.geeksforgeeks.org/wp-content/uploads/20210720224119/MessagingHappyicon.png" width="50">
        Fun Fact Generator
        </h2>
        """
    )

    put_buttons(
        ["Click Me"],
        onclick=get_fun_fact
    )

    hold()

if __name__ == "__main__":
    start_server(main, port=8080, debug=True)
