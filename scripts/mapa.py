"""Cria mapa.html, o fluxo visual da série, a partir dos arquivos do projeto.

Uso: python scripts/mapa.py [--curto]
--curto também escreve na tela um resumo de onde a série parou.
Não edite mapa.html à mão: ele é refeito toda vez.
"""
import argparse
import re
import sys
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
# Etapas que o autor vê, com um trecho da linha correspondente em status.md.
ETAPAS = [
    ("Áudio", "Áudio recebido"), ("Roteiro", "APROVAÇÃO 1"), ("Autorização", "APROVAÇÃO 2"),
    ("Cenas", "Demais clipes"), ("Montagem", "Montagem"), ("Aprovado", "APROVAÇÃO 3"),
    ("Publicado", "Publicado"),
]


def ler(p):
    return p.read_text(encoding="utf-8-sig") if p.is_file() else ""


def campo(texto, nome):
    m = re.search(rf"^\*\*{re.escape(nome)}[^*\n]*:\*\*[ \t]*(.*)$", texto, re.M)
    valor = m.group(1).strip() if m else ""
    return "" if valor.lower().startswith("a definir") else valor


def secao(texto, titulo):
    m = re.search(rf"^## {re.escape(titulo)}[^\n]*\n(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return m.group(1).strip() if m else ""


def tabela(texto):
    linhas = [
        [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
        for l in texto.splitlines() if l.strip().startswith("|")
    ]
    return [l for l in linhas[2:] if any(l)]


def numero(texto):
    m = re.search(r"\d+", texto)
    return int(m.group()) if m else None


def coletar():
    biblia = ler(RAIZ / "serie/biblia.md")
    prontos = {}
    for l in tabela(ler(RAIZ / "serie/linha-do-tempo.md")):
        l += [""] * (5 - len(l))
        if numero(l[0]) is not None:
            prontos[numero(l[0])] = l
    pastas = {numero(p.name): p for p in (RAIZ / "episodios").glob("ep*") if p.is_dir() and numero(p.name)}

    episodios = []
    for n in sorted(set(prontos) | set(pastas)):
        pasta = pastas.get(n)
        status = ler(pasta / "status.md") if pasta else ""
        roteiro = ler(pasta / "02-roteiro.md") if pasta else ""
        itens = re.findall(r"^- \[([ xX])\] (.*)$", status, re.M)
        feitas = [any(m != " " and chave in t for m, t in itens) for _, chave in ETAPAS]
        titulo = re.search(r"^# Episódio\s*\d+\s*:\s*(.+)$", roteiro, re.M)
        titulo = titulo.group(1).strip() if titulo else ""
        linha = prontos.get(n)
        episodios.append({
            "n": n, "titulo": "" if titulo == "título" else titulo, "feitas": feitas,
            "pronto": bool(linha) or feitas[5],
            "resumo": (linha[2] if linha else "") or campo(roteiro, "Resumo"),
            "descobertas": linha[3] if linha else "",
            "gancho": (linha[4] if linha else "") or campo(roteiro, "Gancho final"),
            "proximo": campo(status, "Próximo passo"), "pendencias": campo(status, "Pendências"),
        })

    pessoas = []
    for ficha in sorted((RAIZ / "personagens").glob("*/ficha.md")):
        if ficha.parent.name.startswith("_"):
            continue
        t = ler(ficha)
        nome = re.search(r"^# (.+)$", t, re.M)
        situacao = secao(t, "Situação atual")
        rosto = ficha.parent / "rosto-frente.png"
        pessoas.append({
            "nome": nome.group(1).strip() if nome else ficha.parent.name,
            "tipo": campo(t, "Tipo"),
            "situacao": "" if situacao.startswith("Onde está, com quem") else situacao,
            "historico": [l + [""] * (2 - len(l)) for l in tabela(secao(t, "Histórico"))],
            "rosto": rosto.relative_to(RAIZ).as_posix() if rosto.is_file() else "",
        })
    pessoas.sort(key=lambda p: (p["tipo"] != "fixo", p["nome"]))
    return {
        "nome": campo(biblia, "Nome da série") or "Nossa série",
        "passo": campo(ler(RAIZ / "docs/autor.md"), "Último passo concluído"),
        "episodios": episodios, "pessoas": pessoas,
        "abertas": tabela(secao(biblia, "Tramas abertas")),
    }


def rotulo_ep(texto):
    return f"Episódio {numero(texto)}" if re.fullmatch(r"ep\s*\d+", texto, re.I) else texto


def etapa_atual(e):
    if e["feitas"][6]:
        return "Publicado"
    if e["pronto"]:
        return "Pronto, falta publicar"
    falta = next((nome for (nome, _), ok in zip(ETAPAS, e["feitas"]) if not ok), "")
    return f"Em andamento: {falta}"


CSS = """
:root{--papel:#f7f8f5;--tinta:#20302b;--suave:#566861;--linha:#c5d0ca;--feito:#1e6b50;--agora:#a84b12;--fundo-agora:#fdeee2}
*{box-sizing:border-box}
body{margin:0;background:var(--papel);color:var(--tinta);font:20px/1.55 "Segoe UI",sans-serif}
main{max-width:980px;margin:0 auto;padding:40px 24px 80px}
h1{font:700 44px/1.15 Georgia,serif;margin:0 0 8px;overflow-wrap:anywhere}
h2{font:700 30px/1.2 Georgia,serif;margin:64px 0 20px}
h3{font-size:24px;line-height:1.3;margin:0}
p{margin:8px 0;overflow-wrap:anywhere}
.suave{color:var(--suave)}
.ep{border:2px solid var(--linha);border-radius:12px;padding:22px 24px;background:#fff}
.ep.pronto{border-color:var(--feito)}
.ep.agora{border-color:var(--agora);background:var(--fundo-agora)}
.topo{display:flex;flex-wrap:wrap;gap:4px 20px;justify-content:space-between;align-items:baseline}
.estado{font-weight:700}
.pronto .estado{color:var(--feito)}.agora .estado{color:var(--agora)}
.seta{display:block;width:32px;height:44px;margin:4px auto;color:var(--suave)}
ol.etapas{list-style:none;display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:16px 0 0;font-size:17px}
.etapas li{padding:4px 12px;border:1px solid var(--linha);border-radius:6px;color:var(--suave);background:#fff}
.etapas li.ok{background:var(--feito);border-color:var(--feito);color:#fff}
.gente{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,400px),1fr));gap:20px}
.pessoa{background:#fff;border:1px solid var(--linha);border-radius:12px;padding:22px 24px}
.pessoa img{width:96px;height:96px;object-fit:cover;border-radius:8px;float:right;margin:0 0 8px 16px}
.pessoa ul,.tramas{padding-left:24px;margin:8px 0}
li{overflow-wrap:anywhere}
@media print{.ep,.pessoa{break-inside:avoid}}
"""
SETA = ('<svg class="seta" viewBox="0 0 32 44" aria-hidden="true"><path d="M16 2v36M6 28l10 11 10-11" '
        'fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def pagina(d):
    h = escape
    blocos = []
    for e in d["episodios"]:
        par = lambda rotulo, v: f"<p><strong>{rotulo}:</strong> {h(v)}</p>" if v else ""
        etapas = "".join(
            f'<li class="{"ok" if ok else ""}">{"✓ " if ok else ""}{nome}</li>'
            for (nome, _), ok in zip(ETAPAS, e["feitas"]))
        titulo = f"Episódio {e['n']}" + (f": {e['titulo']}" if e["titulo"] else "")
        blocos.append(
            f'<section class="ep {"pronto" if e["pronto"] else "agora"}"><div class="topo"><h3>{h(titulo)}</h3>'
            f'<span class="estado">{h(etapa_atual(e))}</span></div>'
            f'<p>{h(e["resumo"]) or "A história deste episódio ainda não foi escrita."}</p>'
            + par("Quem descobriu o quê", e["descobertas"]) + par("Como termina", e["gancho"])
            + ("" if e["feitas"][6] else par("Próximo passo", e["proximo"]) + par("Falta resolver", e["pendencias"]))
            + f'<ol class="etapas">{etapas}</ol></section>')
    fluxo = SETA.join(blocos) or "<p>O mapa começa vazio e cresce junto com a sua história. O primeiro episódio vai aparecer aqui.</p>"

    gente = ""
    for p in d["pessoas"]:
        foto = f'<img src="{h(p["rosto"], quote=True)}" alt="Rosto de {h(p["nome"], quote=True)}">' if p["rosto"] else ""
        viveu = "".join(f"<li><strong>{h(rotulo_ep(l[0]))}:</strong> {h(l[1])}</li>" for l in p["historico"])
        gente += (f'<section class="pessoa">{foto}<h3>{h(p["nome"])}</h3>'
                  + (f"<p><strong>Agora:</strong> {h(p['situacao'])}</p>" if p["situacao"] else "")
                  + (f"<p><strong>O que já viveu:</strong></p><ul>{viveu}</ul>" if viveu
                     else '<p class="suave">Ainda não apareceu em um episódio pronto.</p>') + "</section>")
    tramas = "".join(f"<li><strong>{h(l[0])}</strong>{'<br>' + h(l[2]) if len(l) > 2 and l[2] else ''}</li>"
                     for l in d["abertas"])
    return (
        '<!DOCTYPE html>\n<html lang="pt-BR"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>Mapa: {h(d['nome'])}</title><style>{CSS}</style></head><body><main>"
        f"<h1>{h(d['nome'])}</h1><p class=\"suave\">O caminho da história, um episódio depois do outro.</p>"
        f"<h2>Episódios</h2>{fluxo}"
        f"<h2>Personagens</h2><div class=\"gente\">{gente or '<p>Os personagens vão aparecer aqui.</p>'}</div>"
        f"<h2>O que ainda está em aberto</h2>"
        + (f'<ul class="tramas">{tramas}</ul>' if tramas else "<p>Nada em aberto por enquanto.</p>")
        + "</main></body></html>\n")


def curto(d):
    corta = lambda t, n=220: t if len(t) <= n else t[:n - 1].rstrip() + "…"
    linhas = [f"ONDE A SÉRIE PAROU: {d['nome']}", f"Último passo do autor: {d['passo'] or 'nenhum'}"]
    # Só os últimos episódios: o resto está em serie/linha-do-tempo.md.
    if len(d["episodios"]) > 4:
        linhas.append(f"(mais {len(d['episodios']) - 4} episódios antes, em serie/linha-do-tempo.md)")
    for e in d["episodios"][-4:]:
        extra = f" Próximo passo: {e['proximo']}" if e["proximo"] and not e["feitas"][6] else ""
        gancho = f" Gancho: {corta(e['gancho'], 120)}" if e["gancho"] else ""
        linhas.append(f"- Ep. {e['n']} {e['titulo']} [{etapa_atual(e)}]: {corta(e['resumo'])}{gancho}{extra}")
    linhas += [f"- {p['nome']} agora: {corta(p['situacao'], 140)}" for p in d["pessoas"][:12] if p["situacao"]]
    linhas += [f"- Em aberto: {corta(' / '.join(l), 140)}" for l in d["abertas"][:10]]
    return "\n".join(linhas)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--curto", action="store_true")
    a = p.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    dados = coletar()
    (RAIZ / "mapa.html").write_text(pagina(dados), encoding="utf-8", newline="\n")
    print(curto(dados) if a.curto else f"Criado: {RAIZ / 'mapa.html'}")
