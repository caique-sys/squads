#!/usr/bin/env python3
"""
Converte slides HTML em JPG e envia para Google Drive via WF6.

Uso:
  python3 html_to_jpg.py <slides_dir> <folder_id> <folder_name> [client_name]

Exemplo:
  python3 html_to_jpg.py \
    output/slides/serenissima-previsao-semana-2603 \
    1bH7QBlIYZOYYjJF66Chbc18ZQbtH_aOi \
    "Carrossel — Previsão da Semana" \
    serenissima
"""

import os, sys, json, glob, subprocess, tempfile, base64

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WF6_WEBHOOK = "https://toxicfruitfly-n8n.cloudfy.live/webhook/drive-upload"


def html_to_jpg(html_path: str, out_dir: str, quality: int = 90) -> str:
    """Converte um arquivo HTML para JPG usando Chrome headless + sips."""
    basename = os.path.splitext(os.path.basename(html_path))[0]
    png_path = os.path.join(out_dir, f"{basename}.png")
    jpg_path = os.path.join(out_dir, f"{basename}.jpg")

    # Chrome headless → PNG
    subprocess.run([
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--screenshot={png_path}",
        "--window-size=1080,1350",
        f"file://{os.path.abspath(html_path)}"
    ], capture_output=True, check=True)

    # sips: PNG → JPG
    subprocess.run([
        "sips", "-s", "format", "jpeg",
        "-s", "formatOptions", str(quality),
        png_path, "--out", jpg_path
    ], capture_output=True, check=True)

    os.remove(png_path)
    return jpg_path


def upload_to_drive(folder_id: str, folder_name: str, client_name: str, jpg_files: list[str]):
    """Envia os JPGs para o Google Drive via WF6 (usa curl — urllib bloqueado por SSL/Cloudflare)."""
    files = []
    for jpg_path in sorted(jpg_files):
        with open(jpg_path, "rb") as f:
            content_b64 = base64.b64encode(f.read()).decode("utf-8")
        files.append({
            "name": os.path.basename(jpg_path),
            "content_b64": content_b64,
            "mime_type": "image/jpeg"
        })

    payload = json.dumps({
        "client_name": client_name,
        "folder_id": folder_id,
        "folder_name": folder_name,
        "files": files
    })

    payload_file = tempfile.mktemp(suffix=".json")
    with open(payload_file, "w") as f:
        f.write(payload)

    try:
        result = subprocess.run([
            "curl", "-s", "-X", "POST", WF6_WEBHOOK,
            "-H", "Content-Type: application/json",
            "-d", f"@{payload_file}"
        ], capture_output=True, text=True, check=True)
        return json.loads(result.stdout)
    finally:
        os.remove(payload_file)


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(1)

    slides_dir = sys.argv[1]
    folder_id = sys.argv[2]
    folder_name = sys.argv[3]
    client_name = sys.argv[4] if len(sys.argv) > 4 else "cliente"

    # Find HTML slides
    html_files = sorted(glob.glob(os.path.join(slides_dir, "slide-*.html")))
    if not html_files:
        print(f"Nenhum slide-*.html encontrado em: {slides_dir}")
        sys.exit(1)

    print(f"Convertendo {len(html_files)} slides para JPG...")

    jpg_dir = os.path.join(slides_dir, "jpg")
    os.makedirs(jpg_dir, exist_ok=True)

    jpg_files = []
    for i, html_file in enumerate(html_files, 1):
        print(f"  [{i}/{len(html_files)}] {os.path.basename(html_file)} → JPG")
        jpg_path = html_to_jpg(html_file, jpg_dir)
        jpg_files.append(jpg_path)
        print(f"         salvo: {jpg_path}")

    print(f"\nEnviando {len(jpg_files)} JPGs para Google Drive...")
    print(f"  Pasta: {folder_name}")
    print(f"  Folder ID: {folder_id}")

    result = upload_to_drive(folder_id, folder_name, client_name, jpg_files)
    print(f"\nResposta WF6: {result}")
    print("\nConcluído.")


if __name__ == "__main__":
    main()
