"""Read serial CSV lines from the ESP32 and print a live summary."""
import sys
import argparse

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("port", help="Serial device, e.g. COM3 or /dev/ttyUSB0")
    ap.add_argument("--baud", type=int, default=115200)
    args = ap.parse_args()

    try:
        import serial
    except ImportError:
        sys.exit("Install pyserial: pip install pyserial")

    with serial.Serial(args.port, args.baud, timeout=1) as ser:
        print("Reading spirometry stream... (Ctrl+C to stop)")
        count = 0
        for raw in ser:
            line = raw.decode("utf-8", "replace").strip()
            if not line or line.startswith("#") or line.startswith("t_ms"):
                continue
            parts = line.split(",")
            if len(parts) == 3:
                count += 1
                if count % 10 == 0:
                    print(f"samples={count}  last={line}")
if __name__ == "__main__":
    main()
