# 🧠 Python Network Sniffer

This is a simple yet powerful network packet sniffer built in Python.

## 📦 Features
- Sniff packets using raw sockets or Scapy
- Parse and display Ethernet and IPv4 headers
- Log output to `logs/sniff.log`
- Modular, testable structure

## 🚀 Run Instructions

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the sniffer
Linux/macOS:
```bash
sudo python3 main.py --iface eth0
```

Windows (Scapy only):
- Run as administrator in PyCharm or CMD.

### 3. Use with arguments
- `--scapy`: Use Scapy instead of raw sockets
- `--iface eth0`: Interface to sniff on
- `--filter tcp`: Apply BPF filter (Scapy only)

## 🧪 Run Unit Tests
```bash
python3 -m unittest discover tests
```

## 🔐 Permissions
Raw socket sniffing requires administrator/root access.