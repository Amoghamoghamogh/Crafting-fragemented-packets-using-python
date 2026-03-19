from scapy.all import IP, TCP, Raw, fragment, send
import random
import time
import sys
sys.stdout.reconfigure(encoding='utf-8')

target_ip = "10.0.12.1"   # CHANGE THIS (your Wireshark machine)
target_port = 80
source_port = 44444          # Unique source port for filtering
packet_count = 10000

print(f"[INFO] Starting fragmented packet simulation...")
print(f"[INFO] Target: {target_ip}:{target_port}")
print(f"[INFO] Source Port: {source_port}")
print(f"[INFO] Packet count: {packet_count}")
print("=" * 60)

for i in range(packet_count):
    # Create base IP packet with random ID
    ip_id = random.randint(1000, 5000)
    ip = IP(dst=target_ip, id=ip_id)

    # TCP SYN packet with fixed source port
    tcp = TCP(sport=source_port, dport=target_port, flags="S")

    payload = Raw(load="X" * 100)

    packet = ip / tcp / payload

    # Fragment the packet
    fragments = fragment(packet, fragsize=24)

    print(f"[PACKET {i+1}] IP_ID={ip_id} -> Fragmented into {len(fragments)} pieces")

    for j, frag in enumerate(fragments):
        send(frag, verbose=0)
        print(f"  └── Fragment {j+1}: Offset={frag.frag} | MF={'Yes' if frag.flags.MF else 'No'}")

    time.sleep(0.5)

print("=" * 60)
print("[INFO] Completed fragmented packet transmission.")
