from scapy.all import sniff, IP, TCP

def process_packet(packet):
    if IP in packet and TCP in packet:
        src = packet[IP].src
        dst_port = packet[TCP].dport

        print("Packet from:", src, "to port:", dst_port)

        if dst_port == 80:
            print("BLOCKED")
        else:
            print("ALLOWED")

print("Firewall running...")
sniff(prn=process_packet, store=False)
