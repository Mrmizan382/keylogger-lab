#!/usr/bin/env python3

import json
import os
import time
import signal
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from colorama import Fore, Style, init

init(autoreset=True)

HOST = "0.0.0.0"
PORT = 4444
LOG_FILE = "http_listener.log"
MAX_BODY = 1024 * 1024

request_count = 0
start_time = datetime.now().astimezone()


def banner():
    os.system("clear" if os.name != "nt" else "cls")

    print(Fore.CYAN + r"""
  ██╗  ██╗████████╗████████╗██████╗
  ██║  ██║╚══██╔══╝╚══██╔══╝██╔══██╗
  ███████║   ██║      ██║   ██████╔╝
  ██╔══██║   ██║      ██║   ██╔═══╝
  ██║  ██║   ██║      ██║   ██║
  ╚═╝  ╚═╝   ╚═╝      ╚═╝   ╚═╝

       HTTP SECURITY TEST LISTENER
    """ + Style.RESET_ALL)

    print(Fore.CYAN + "  " + "━" * 57)

    print(
        Fore.GREEN + "  SERVER STATUS  : " +
        Fore.WHITE + "ONLINE"
    )
    print(
        Fore.GREEN + "  LISTEN ADDRESS : " +
        Fore.WHITE + f"http://{HOST}:{PORT}"
    )
    print(
        Fore.GREEN + "  LOG FILE       : " +
        Fore.WHITE + LOG_FILE
    )
    print(
        Fore.GREEN + "  MAX PAYLOAD    : " +
        Fore.WHITE + "1 MB"
    )

    print(Fore.CYAN + "  " + "━" * 57)
    print(Fore.YELLOW + "  Waiting for incoming requests...")
    print()


def write_log(content):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(content + "\n")


def format_payload(data):
    try:
        parsed = json.loads(data)
        return json.dumps(
            parsed,
            indent=4,
            ensure_ascii=False
        )
    except (json.JSONDecodeError, TypeError):
        return data if data else "(Empty payload)"


def panel(title, lines):
    width = 59

    print(Fore.CYAN + "\n  ┌" + "─" * width + "┐")
    print(
        Fore.CYAN + "  │ " +
        Fore.WHITE + Style.BRIGHT +
        title.ljust(width - 1) +
        Fore.CYAN + "│"
    )
    print(Fore.CYAN + "  ├" + "─" * width + "┤")

    for line in lines:
        print(
            Fore.CYAN + "  │ " +
            Fore.WHITE + line[:width - 1].ljust(width - 1) +
            Fore.CYAN + "│"
        )

    print(Fore.CYAN + "  └" + "─" * width + "┘")


class HTTPListener(BaseHTTPRequestHandler):

    def _send_json(self, obj, status=200):
        body = json.dumps(obj).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def process_request(self):

        global request_count
        request_count += 1

        timestamp = datetime.now().astimezone()
        timestamp_str = timestamp.isoformat(timespec="seconds")

        client_ip = self.client_address[0]
        method = self.command
        path = self.path

        content_length = int(
            self.headers.get("Content-Length", 0)
        )

        if content_length < 0 or content_length > MAX_BODY:
            self.send_error(413, "Payload too large")
            return

        raw = self.rfile.read(content_length)

        data = raw.decode("utf-8", errors="replace")
        payload = format_payload(data)

        content_type = self.headers.get(
            "Content-Type", "Unknown"
        )

        user_agent = self.headers.get(
            "User-Agent", "Unknown"
        )

        method_colors = {
            "GET": Fore.GREEN,
            "POST": Fore.YELLOW,
            "PUT": Fore.BLUE,
            "PATCH": Fore.MAGENTA,
            "DELETE": Fore.RED
        }

        method_color = method_colors.get(
            method, Fore.WHITE
        )

        panel("INCOMING HTTP REQUEST", [
            f"Request ID   : #{request_count}",
            f"Timestamp    : {timestamp_str}",
            f"Source IP    : {client_ip}",
            f"Method       : {method}",
            f"Path         : {path}",
            f"Content-Type : {content_type}",
            f"Payload Size : {len(raw)} bytes"
        ])

        print(
            Fore.CYAN + "\n  METHOD     : " +
            method_color + Style.BRIGHT + method
        )

        print(
            Fore.CYAN + "  USER-AGENT : " +
            Fore.WHITE + user_agent[:150]
        )

        print(Fore.CYAN + "\n  PAYLOAD")
        print(Fore.WHITE + "  " + "-" * 57)

        for line in payload.splitlines() or ["(Empty payload)"]:
            print(Fore.WHITE + "  " + line)

        print(Fore.CYAN + "  " + "-" * 57)

        log_entry = (
            f"[{timestamp_str}]\n"
            f"Request: #{request_count}\n"
            f"Source: {client_ip}\n"
            f"Method: {method}\n"
            f"Path: {path}\n"
            f"Content-Type: {content_type}\n"
            f"User-Agent: {user_agent}\n"
            f"Payload:\n{payload}\n"
            + "=" * 65
        )

        write_log(log_entry)

        self._send_json({
            "status": "received",
            "request_id": request_count,
            "timestamp": timestamp_str
        })

        print(
            Fore.GREEN +
            f"\n  [+] RESPONSE: 200 OK | REQUEST #{request_count}"
        )

    def do_POST(self):
        self.process_request()

    def do_GET(self):
        self.process_request()

    def do_PUT(self):
        self.process_request()

    def do_PATCH(self):
        self.process_request()

    def do_DELETE(self):
        self.process_request()

    def log_message(self, *args):
        pass


if __name__ == "__main__":

    banner()

    server = None

    try:
        server = ThreadingHTTPServer(
            (HOST, PORT),
            HTTPListener
        )

        server.serve_forever()

    except KeyboardInterrupt:
        print(
            Fore.YELLOW +
            "\n\n  [!] Listener stopped by user."
        )

    except OSError as e:
        print(
            Fore.RED +
            f"\n  [-] Server error: {e}"
        )

    finally:
        if server:
            server.server_close()

        print(
            Fore.GREEN +
            "  [+] Server closed."
        )
