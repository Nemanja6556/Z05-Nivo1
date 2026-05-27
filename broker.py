# Klijent ne zna lokaciju servera. Broker raspoređuje zahteve ravnomerno na server1, server2 i server3 tako da
# nijedan nije preopterećen. Svaki server odgovara na zahtev, broker prosleđuje odgovor klijentu.

class Server:
    def __init__(self, name):
        self.name = name

    def handle_request(self, request):
        return f"{self.name} obradio zahtev: {request}"


class Broker:
    def __init__(self):
        self.servers = [
            Server("Server1"),
            Server("Server2"),
            Server("Server3")
        ]
        self.current = 0

    def process_request(self, request):
        server = self.servers[self.current]
        self.current = (self.current + 1) % len(self.servers)
        return server.handle_request(request)