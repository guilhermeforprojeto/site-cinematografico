#!/usr/bin/env python3
"""Transforma um vídeo em sequência de quadros WebP para site cinematográfico.

Uso:
  python video_para_quadros.py cena1.mp4 site/quadros/cena1 --quadros 150 --largura 1600
  python video_para_quadros.py cena1.mp4 site/quadros/cena1-celular --quadros 90 --largura 800
  python video_para_quadros.py cena1.mp4 saida --recortar-verde   # fundo verde vira transparente

Precisa do ffmpeg instalado (ffmpeg.org). Não envia nada para a internet.
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

def duracao(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "json", str(video)], capture_output=True, text=True, check=True)
    return float(json.loads(r.stdout)["format"]["duration"])

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("saida")
    ap.add_argument("--quadros", type=int, default=120, help="quantos quadros tirar do vídeo (padrão 120)")
    ap.add_argument("--largura", type=int, default=1600, help="largura em pixels (padrão 1600)")
    ap.add_argument("--qualidade", type=int, default=78, help="qualidade WebP de 0 a 100 (padrão 78)")
    ap.add_argument("--recortar-verde", action="store_true", help="tira fundo verde (chroma key) e gera transparência")
    a = ap.parse_args()

    for prog in ("ffmpeg", "ffprobe"):
        if not shutil.which(prog):
            sys.exit(f"❌ Não achei o {prog}. Instale o ffmpeg e tente de novo.")
    video = Path(a.video)
    if not video.is_file():
        sys.exit(f"❌ Vídeo não encontrado: {video}")
    saida = Path(a.saida)
    saida.mkdir(parents=True, exist_ok=True)
    if any(saida.glob("*.webp")):
        sys.exit(f"❌ A pasta {saida} já tem quadros. Use uma pasta vazia para não misturar cenas.")

    fps = a.quadros / duracao(video)
    filtros = [f"fps={fps:.6f}", f"scale={a.largura}:-2:flags=lanczos"]
    if a.recortar_verde:
        filtros += ["colorkey=0x00FF00:0.30:0.10", "format=yuva420p"]
    cmd = ["ffmpeg", "-v", "error", "-i", str(video), "-vf", ",".join(filtros),
           "-c:v", "libwebp", "-quality", str(a.qualidade), "-compression_level", "6",
           "-frames:v", str(a.quadros), str(saida / "%03d.webp")]
    subprocess.run(cmd, check=True)

    arquivos = sorted(saida.glob("*.webp"))
    total = sum(f.stat().st_size for f in arquivos)
    maior = max((f.stat().st_size for f in arquivos), default=0)
    print(f"✅ {len(arquivos)} quadros em {saida}")
    print(f"   Peso total: {total/1024/1024:.1f} MB · maior quadro: {maior/1024:.0f} KB")
    limite = 60 if a.largura > 1000 else 30
    if maior / 1024 > limite:
        print(f"⚠️  Quadro acima de {limite} KB. Baixe --qualidade ou --largura (veja docs/04).")

if __name__ == "__main__":
    main()
