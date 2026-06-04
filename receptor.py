from scapy.all import sniff, ICMP, Raw

print("[*] Escuchando la red en busca de pings secretos...")

def analizar(pkt):
    if pkt.haslayer(ICMP) and pkt[ICMP].type == 8: # Si es petición de ping
        if pkt.haslayer(Raw):
            secreto = pkt[Raw].load.decode(errors='ignore')
            print(f"[¡ALERTA!] Datos exfiltrados: {secreto}")

sniff(iface="Software Loopback Interface 1", filter="icmp", prn=analizar, store=0)