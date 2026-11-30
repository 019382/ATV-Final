from collections import deque
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path


class Senha:
    def __init__(self, numero, preferencial):
        self.numero = numero
        self.preferencial = preferencial

    def codigo(self):
        prefixo = "P" if self.preferencial else "C"
        return f"{prefixo}{self.numero:03d}"


class FilaAtendimento:
    def __init__(self):
        self.__comuns = deque()
        self.__preferenciais = deque()
        self.__observadores = []
        self.__proximo = {False: 1, True: 1}

    def registrar_observador(self, observador):
        self.__observadores.append(observador)

    def retirar_senha(self, preferencial):
        fila = self.__preferenciais if preferencial else self.__comuns
        senha = Senha(self.__proximo[preferencial], preferencial)
        self.__proximo[preferencial] += 1
        fila.append(senha)
        return senha

    def quantidades(self):
        return len(self.__comuns), len(self.__preferenciais)

    def chamar_proxima(self):
        fila = self.__preferenciais or self.__comuns
        if not fila:
            return None

        senha = fila.popleft()
        for observador in self.__observadores:
            observador.atualizar(senha)
        return senha

class Painel:
    def __init__(self):
        self.senha_atual = "—"
        self.mensagem = "Aguardando a primeira chamada."

    def atualizar(self, senha):
        self.senha_atual = senha.codigo()
        self.mensagem = "Dirija-se ao balcão."


class AvisoCelular:
    def __init__(self):
        self.mensagem = "Nenhuma notificação enviada."

    def atualizar(self, senha):
        self.mensagem = f"Chegou a vez da senha {senha.codigo()}!"


fila = FilaAtendimento()
painel = Painel()
celular = AvisoCelular()
fila.registrar_observador(painel)
fila.registrar_observador(celular)
pagina = Path(__file__).with_name("index.html").read_text(encoding="utf-8")


class Aplicacao(BaseHTTPRequestHandler):
    mensagem = "Escolha o tipo de senha para entrar na fila."

    def do_GET(self):
        if self.path != "/":
            self.send_error(404)
            return

        comuns, preferenciais = fila.quantidades()
        html = (
            pagina.replace("{{comuns}}", str(comuns))
            .replace("{{preferenciais}}", str(preferenciais))
            .replace("{{resultado}}", Aplicacao.mensagem)
            .replace("{{senha_atual}}", painel.senha_atual)
            .replace("{{painel}}", painel.mensagem)
            .replace("{{celular}}", celular.mensagem)
        )
        conteudo = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(conteudo)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(conteudo)

    def do_POST(self):
        if self.path in ("/comum", "/preferencial"):
            senha = fila.retirar_senha(self.path == "/preferencial")
            Aplicacao.mensagem = f"Senha emitida: {senha.codigo()}."
        elif self.path == "/chamar":
            senha = fila.chamar_proxima()
            Aplicacao.mensagem = (
                f"Senha chamada: {senha.codigo()}." if senha else "A fila está vazia."
            )
        else:
            self.send_error(404)
            return

        self.send_response(303)
        self.send_header("Location", "/")
        self.end_headers()


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 8000), Aplicacao) as servidor:
        print("Fila Fácil rodando em http://127.0.0.1:8000", flush=True)
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            pass
