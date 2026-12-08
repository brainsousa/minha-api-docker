
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Minha primeira API com Docker!"

    @app.route("/status")
    def status():
        return {
                "status": "online",
                        "versao": "2.0"
                            }

                            @app.route("/sobre")
                            def sobre():
                                return {
                                        "aplicacao": "Minha primeira API com Docker",
                                                "desenvolvedor": "EBRAIM"
                                                    }

                                                    if __name__ == "__main__":
                                                        app.run(host="0.0.0.0", port=3000)
