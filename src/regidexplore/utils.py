from datetime import datetime

def format_bytes(size: int) -> str:
    units = ["Bytes", "KB", "MB", "GB", "TB", "PB"]
    power = 1024

    for unit in units:
        if abs(size) < power:
            return f"{size:.1f} {unit}"
        size /= power

    return f"{size:.1f} EB"
    

def format_time(timestamp: str) -> str:
    return datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M")