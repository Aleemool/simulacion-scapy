from scapy.all import IP, ICMP, Raw, send

# Enviamos el ping a nosotros mismos (127.0.0.1) para simular el canal
paquete = IP(dst="127.0.0.1")/ICMP(type=8)/Raw(load="CONTRASENA_SECRETA_2026")

print("[*] Enviando el paquete espía con el secreto...")
send(paquete)