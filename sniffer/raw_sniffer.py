"""
raw_sniffer.py
Contains the raw socket implementation of the sniffer.
"""
import socket
import struct
import logging
from sniffer.parser_utils import mac_format, ipv4_format, format_multi_line

def run_raw_sniffer():
    logging.info("Raw socket sniffer started.")
    conn = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.ntohl(3))

    while True:
        raw_data, _ = conn.recvfrom(65536)
        dest_mac, src_mac, proto, data = ethernet_frame(raw_data)

        print(f"nEthernet Frame:\n Src: {src_mac} | Dst: {dest_mac} | proto: {proto}")

        if  proto == 8: #Ipv4
            version, header_len, ttl, proto, src, target, data = ipv4_packet(data)
            print(f"  Ipv4 packet:\n   Version: {version}, TTL: {ttl}")
            print(f"      from: {src} -> To: {target}, protocol: {proto}")
            print(format_multi_line("   Data: ", data))

def ethernet_frame(data):
    dest, src, proto = struct.unpack(" ! 6s 6s H", data[:14])
    return mac_format(dest), mac_format(src), socket.htons(proto), data[14:]

def ipv4_packet(data):
    version_header_len = data[0]
    version = version_header_len >> 4
    header_len = (version_header_len & 15 * 5)
    ttl, proto, src, target = struct.unpack("! 8x B B 2x 4s 4s", data[20])
    return version, header_len, ttl, proto, ipv4_format(src), ipv4_format(target), data[header_len:]
