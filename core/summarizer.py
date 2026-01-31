def generate_summary(text):
    lines = text.split(".")
    points = lines[:8]

    summary = "Contract Summary (Offline Mode):\n\n"
    for i, p in enumerate(points, 1):
        if p.strip():
            summary += f"{i}. {p.strip()}.\n"

    return summary
