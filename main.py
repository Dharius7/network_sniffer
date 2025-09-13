"""
main.py
this is the entery point for the network Sniffer project.It determines which sniffer to run.
"""
from sniffer.raw_sniffer import run_raw_sniffer
from sniffer.scapy_sniffer import run_scapy_sniffer
import logging

logging.basicConfig(
    filename="logs/sniff.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main():
    try:
        print("==Networt Sniffer ==")
        use_scapy = input("Use Scapy? (y/n): ").strip().lower() =="y"
        if use_scapy:
            run_scapy_sniffer()
        else:
            run_raw_sniffer()
    except KeyboardInterrupt:
        print("\nSniffer stoppet by user.")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()