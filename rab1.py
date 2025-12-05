from http.server import BaseHTTPRequestHandler, HTTPServer

Tovar_group = {
    1: ['Дрель-шуруповерт CAT DX12 1 for All 18V', '13199', 'Дрель-шуруповерт CAT DX12 – мощный ударный инструмент с надежным и долговечным бесщеточным двигателем.'],
    2: ['Дрель-шуруповерт Makita DDF485RFE LXT 18V', '26999', 'Безударная дрель-шуруповерт Makita DDF485RFE – удобный аккумуляторный прибор с бесщеточным двигателем и нескользящей прорезиненной ручкой.'],
    3: ['Дрель-шуруповерт DeWalt DCD791D2 XR FLEXVOLТ 18/54V', '26999', 'Шуруповерт DeWalt DCD791D2 совмещает функционал достаточно мощной аккумуляторной дрели и практичного устройства для работы с разными видами крепежа. '],
}

site_title = "<h1>Магазин</h1>"

class MyGPUStoreHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = self.path

        if path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()

            response = site_title
            response += "<h2>Наши товары:</h2>"
            response += "<ul>"
            for tovar_id, tovar_info in Tovar_group.items():
                response += f'<li><a href="/tovar/{tovar_id}">{tovar_info[0]}</a></li>'
            response += "</ul>"

            self.wfile.write(response.encode('utf-8'))

        elif path.startswith('/tovar/'):
            tovar_id_str = path[len('/tovar/'):]
            tovar_id = int(tovar_id_str)
            if tovar_id in Tovar_group:
                tovar_info = Tovar_group[tovar_id]
                self.send_response(200)
                self.send_header('Content-type', 'text/html; charset=utf-8')
                self.end_headers()

                response = f"<h3>{tovar_info[0]}</h3>"
                response += f"<p>Цена: {tovar_info[1]} руб.</p>"
                response += f"<p>Описание: {tovar_info[2]}</p>"
                response += '<p><a href="/">Назад к списку</a></p>'

                self.wfile.write(response.encode('utf-8'))
            else:
                self.send_error(404, "Товар не найден")



def run(http_server=HTTPServer, handler=BaseHTTPRequestHandler):
    httpd = http_server(('', 8000), handler)
    print("Сервер запущен на http://localhost:8000")
    httpd.serve_forever()

if __name__ == "__main__":
    run(HTTPServer, MyGPUStoreHandler)