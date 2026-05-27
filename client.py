# Klijent ne zna lokaciju servera. Broker raspoređuje zahteve ravnomerno na server1, server2 i server3 tako da
# nijedan nije preopterećen. Svaki server odgovara na zahtev, broker prosleđuje odgovor klijentu.

from broker import Broker

broker = Broker()

for i in range(1, 7):
    zahtev = f"Zahtev {i}"
    odgovor = broker.process_request(zahtev)
    print(odgovor)