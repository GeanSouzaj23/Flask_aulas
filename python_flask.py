from flask import Flask, render_template, render_template_string

app = Flask("lista")

filmes = ["Batman", "barbie", "Era do gelo", "O hobbit"]
@app.route("/")
def home_page():
    return "Hello world!!"

@app.route("/filmes")
def filmes_lista():
    lista = f""
    for f in filmes:
        lista += f"{f}, "
    return lista
app.run(debug=True)