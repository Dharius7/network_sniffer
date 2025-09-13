"""
parser_utils.py

Utility functions for formatting MAC and IP addresses, and displaying data.
"""

import textwrap

def mac_format(mac_bytes):
    """Format MAC address from bytes to string."""
    return ':'.join(format(b, '02x') for b in mac_bytes)

def ipv4_format(addr_bytes):
    """Format IPv4 address from bytes to string."""
    return '.'.join(map(str, addr_bytes))

def format_multi_line(prefix, string, size=80):
    """Format multi-line binary data for display."""
    size -= len(prefix)
    if isinstance(string, bytes):
        string = ''.join(r'\x{:02x}'.format(byte) for byte in string)
    return '\n'.join([prefix + line for line in textwrap.wrap(string, size)])