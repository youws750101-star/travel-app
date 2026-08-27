import socket

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

if __name__ == "__main__":
    ip = get_local_ip()
    print("=" * 50)
    print(f"📱 您的電腦局域網 IP 為: {ip}")
    print(f"🔗 請在手機瀏覽器輸入: http://{ip}:5000")
    print("=" * 50)
