"""
scapy_sniffer.py

Contains Scapy-based implementation of the sniffer.
"""

import logging

try:
    from scapy.all import sniff, Ether, IP
except ImportError:
    raise ImportError("Scapy not install. Install it with pip install scapy")

def run_scapy_sniffer():
    def process_packet(packet):
        if packet.haslayer(IP):
            print(f"\nScapy Packet: {packet[Ether].src} -> {packet[Ether].dst} | "
                  f"{packet[IP].src} -> {packet[IP].dst} | proto: {packet[IP.proto]}")
    logging.info("Scapy sniffer started")
    sniff(prn=process_packet, store=False)