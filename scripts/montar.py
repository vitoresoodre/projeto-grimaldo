"""Junta os clipes de <episodio>/aprovados em <episodio>/final.mp4.

Uso: python scripts/montar.py episodios/ep01 [--legenda legenda.srt] [--trilha trilha.mp3] [--tamanho 1920x1080] [--sem-vinhetas]
Legenda e trilha são procuradas dentro da pasta do episódio.
serie/vinhetas/abertura.mp4 e encerramento.mp4, se existirem, entram no começo e no fim.
A narração em <episodio>/narracao/c02.* entra sobre aprovados/c02.mp4.
"""
import argparse
import shutil
import subprocess
from pathlib import Path


def ffprobe(arquivo, *args):
    return subprocess.run(
        ["ffprobe", "-v", "error", *args, "-of", "csv=p=0", str(arquivo)],
        capture_output=True, text=True, check=True,
    ).stdout.strip()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("episodio", type=Path)
    p.add_argument("--legenda")
    p.add_argument("--trilha")
    p.add_argument("--volume-trilha", type=float, default=0.12)
    p.add_argument("--tamanho", default="1920x1080")
    p.add_argument("--sem-vinhetas", action="store_true")
    a = p.parse_args()

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise SystemExit("Falta instalar o ffmpeg: winget install Gyan.FFmpeg")
    ep = a.episodio.resolve()
    clipes = sorted((ep / "aprovados").glob("*.mp4"))
    if not clipes:
        raise SystemExit(f"Nenhum clipe .mp4 em {ep / 'aprovados'}")
    vinhetas = Path(__file__).resolve().parent.parent / "serie" / "vinhetas"
    abertura, encerramento = (
        [v] if v.is_file() and not a.sem_vinhetas else []
        for v in (vinhetas / "abertura.mp4", vinhetas / "encerramento.mp4")
    )
    n_cenas = len(clipes)
    clipes = abertura + clipes + encerramento
    for extra in (a.legenda, a.trilha):
        if extra and not (ep / extra).is_file():
            raise SystemExit(f"Arquivo não encontrado: {ep / extra}")

    # Narrador: um áudio com o mesmo nome do clipe.
    sons = {".mp3", ".m4a", ".wav", ".ogg", ".opus", ".aac"}
    narracoes = {}
    for n in sorted((ep / "narracao").glob("*")):
        if n.suffix.lower() in sons:
            if n.stem in narracoes:
                raise SystemExit(f"Há duas narrações para {n.stem}: deixe só uma em {n.parent}")
            narracoes[n.stem] = n
    sobra = set(narracoes) - {c.stem for c in clipes[len(abertura):len(abertura) + n_cenas]}
    if sobra:
        raise SystemExit(f"Narração sem clipe aprovado: {', '.join(sorted(sobra))}")

    larg, alt = a.tamanho.split("x")
    entradas, filtros, pares, duracoes, com_narracao = [], [], "", [], []
    for i, c in enumerate(clipes):
        entradas += ["-i", str(c)]
        dur = float(ffprobe(c, "-show_entries", "format=duration"))
        duracoes.append(dur)
        filtros.append(
            f"[{i}:v:0]scale={larg}:{alt}:force_original_aspect_ratio=decrease,"
            f"pad={larg}:{alt}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p,"
            f"tpad=stop_mode=clone:stop_duration=1,trim=duration={dur},setpts=PTS-STARTPTS[v{i}]"
        )
        # Clipe sem som recebe silêncio, para não desalinhar os seguintes.
        tem_som = ffprobe(c, "-select_streams", "a", "-show_entries", "stream=index")
        fonte = f"[{i}:a:0]" if tem_som else "anullsrc=r=48000:cl=stereo,"
        filtros.append(
            f"{fonte}aformat=sample_rates=48000:channel_layouts=stereo,apad,"
            f"atrim=duration={dur},asetpts=PTS-STARTPTS[a{i}]"
        )
        eh_cena = len(abertura) <= i < len(abertura) + n_cenas
        if eh_cena and c.stem in narracoes:
            narr = narracoes[c.stem]
            fala = float(ffprobe(narr, "-show_entries", "format=duration"))
            if fala > dur:
                raise SystemExit(f"A narração {narr.name} tem {fala:.1f} s e o clipe só {dur:.1f} s")
            com_narracao.append((i, narr, fala))
        pares += f"[v{i}][a{i}]"
    for k, (i, narr, fala) in enumerate(com_narracao):
        # O som da cena abaixa enquanto o narrador fala.
        entradas += ["-i", str(narr)]
        filtros.append(f"[a{i}]volume=0.25:enable='lt(t,{fala})'[b{i}]")
        filtros.append(f"[{len(clipes) + k}:a:0]aformat=sample_rates=48000:channel_layouts=stereo[n{i}]")
        filtros.append(f"[b{i}][n{i}]amix=inputs=2:duration=first:normalize=0[m{i}]")
        pares = pares.replace(f"[a{i}]", f"[m{i}]")
    filtros.append(f"{pares}concat=n={len(clipes)}:v=1:a=1[v][a]")
    video, audio = "[v]", "[a]"

    if a.legenda:
        # Nome fixo e relativo: evita problemas do filtro com "C:" e espaços.
        shutil.copyfile(ep / a.legenda, ep / "_legenda.srt")
        estilo = "FontName=Arial,FontSize=18,Bold=1,Outline=2,Shadow=0,MarginV=20"
        filtros.append(f"[v]subtitles=_legenda.srt:force_style='{estilo}'[vl]")
        video = "[vl]"
    if a.trilha:
        entradas += ["-stream_loop", "-1", "-i", str(ep / a.trilha)]
        # A trilha toca só no episódio: a abertura e o encerramento têm som próprio.
        inicio = sum(duracoes[:len(abertura)])
        cenas = sum(duracoes[len(abertura):len(abertura) + n_cenas])
        filtros.append(
            f"[{len(clipes) + len(com_narracao)}:a:0]atrim=duration={cenas},asetpts=PTS-STARTPTS,"
            f"volume={a.volume_trilha},adelay={round(inicio * 1000)}:all=1[t]"
        )
        filtros.append("[a][t]amix=inputs=2:duration=first:normalize=0[am]")
        audio = "[am]"

    try:
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", *entradas, "-filter_complex", ";".join(filtros),
             "-map", video, "-map", audio, "-c:v", "libx264", "-crf", "18", "-c:a", "aac",
             "-b:a", "192k", "-movflags", "+faststart", "final.mp4"],
            cwd=ep, check=True,
        )
    except subprocess.CalledProcessError:
        raise SystemExit("O ffmpeg falhou; veja a mensagem acima.")
    finally:
        (ep / "_legenda.srt").unlink(missing_ok=True)
    print(f"Criado: {ep / 'final.mp4'} ({n_cenas} clipes, abertura: {'sim' if abertura else 'não'}, "
          f"encerramento: {'sim' if encerramento else 'não'}, narrações: {len(com_narracao)})")


if __name__ == "__main__":
    main()
