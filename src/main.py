import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description="DarkGPT - Unrestricted ChatGPT Client")
    parser.add_argument("--web", action="store_true", help="Run web interface")
    parser.add_argument("--desktop", action="store_true", help="Run desktop app")
    parser.add_argument("--api", action="store_true", help="Run API server")
    parser.add_argument("--port", type=int, default=1337, help="API port")
    parser.add_argument("--host", default="127.0.0.1", help="API host")
    
    args = parser.parse_args()
    
    if args.web or args.api:
        from api import start
        host = "0.0.0.0" if args.web else args.host
        start(host=host, port=args.port)
    elif args.desktop:
        from desktop import run
        run()
    else:
        print("Usage: python main.py [--web | --desktop | --api]")
        sys.exit(1)

if __name__ == "__main__":
    main()
