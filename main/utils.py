def detect_threat(ip):
    # simple demo logic
    if ip.startswith("192"):
        return "Low"
    elif ip.startswith("10"):
        return "Medium"
    else:
        return "High"