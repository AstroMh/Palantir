from scapy.all import sniff, IP

def callback(pkt):
    if IP in pkt:
        print(f"From: {pkt[IP].src} -> To: {pkt[IP].dst}")

print("[+] Sniffing on host... (Ctrl+C to stop)")
sniff(prn=callback, iface="VMware Network Adapter VMnet1")
