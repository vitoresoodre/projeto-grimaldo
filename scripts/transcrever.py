"""Transcreve áudio ou vídeo em português. Cria .txt (com tempos) e .srt ao lado do arquivo.

Uso: python scripts/transcrever.py caminho/audio.m4a [--modelo small]
"""
import argparse
import shutil
import subprocess
from pathlib import Path


def tempo(s, sep=","):
    ms = round(s * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02}{sep}{ms:03}"


def ler_audio(arquivo):
    # Lê pelo ffmpeg: o leitor do faster-whisper quebra com versões novas do PyAV.
    import numpy as np

    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(arquivo), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
        capture_output=True,
    )
    if r.returncode:
        raise SystemExit("O ffmpeg não conseguiu ler o áudio:\n" + r.stderr.decode(errors="replace"))
    return np.frombuffer(r.stdout, dtype=np.float32)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("arquivo", type=Path)
    p.add_argument("--modelo", default="small", help="tiny, small, medium ou large-v3 (maior = melhor e mais lento)")
    a = p.parse_args()
    if not a.arquivo.is_file():
        raise SystemExit(f"Arquivo não encontrado: {a.arquivo}")
    if not shutil.which("ffmpeg"):
        raise SystemExit("Falta instalar o ffmpeg: winget install Gyan.FFmpeg")
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        raise SystemExit("Falta instalar: python -m pip install -r requirements.txt")

    modelo = WhisperModel(a.modelo, device="cpu", compute_type="int8")
    trechos, _ = modelo.transcribe(ler_audio(a.arquivo), language="pt", vad_filter=True)
    trechos = list(trechos)
    if not trechos:
        raise SystemExit("Nenhuma fala encontrada no arquivo.")

    txt = "\n".join(f"[{tempo(t.start, '.')}] {t.text.strip()}" for t in trechos)
    srt = "\n".join(
        f"{i}\n{tempo(t.start)} --> {tempo(t.end)}\n{t.text.strip()}\n" for i, t in enumerate(trechos, 1)
    )
    for ext, conteudo in ((".txt", txt), (".srt", srt)):
        destino = a.arquivo.with_suffix(ext)
        destino.write_text(conteudo + "\n", encoding="utf-8")
        print(f"Criado: {destino}")


if __name__ == "__main__":
    main()
