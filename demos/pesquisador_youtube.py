#!/usr/bin/env python3
import urllib.request
import urllib.parse
import json
import os
from datetime import datetime, timedelta, timezone

API_KEY = "AIzaSyDcn_CVNmpKt5F2LuU-NG6XFyKmFYGnrKw"
OUTPUT_DIR = "/home/workspace/projetos/youtube-ia-local"

TERMOS = [
    "AI agents local LLM",
    "Ollama tutorial 2026",
    "autonomous agents python",
    "agentes IA local ollama",
    "CrewAI Ollama tutorial",
]

def buscar_videos(termo, publicado_apos):
    url = (
        f"https://www.googleapis.com/youtube/v3/search"
        f"?part=snippet&q={urllib.parse.quote(termo)}"
        f"&type=video&order=viewCount&maxResults=3"
        f"&publishedAfter={publicado_apos}"
        f"&key={API_KEY}"
    )
    try:
        req = urllib.request.urlopen(url, timeout=10)
        return json.loads(req.read()).get("items", [])
    except Exception as e:
        print(f"Erro: {e}")
        return []

def buscar_estatisticas(video_ids):
    ids = ",".join(video_ids)
    url = f"https://www.googleapis.com/youtube/v3/videos?part=statistics&id={ids}&key={API_KEY}"
    try:
        req = urllib.request.urlopen(url, timeout=10)
        return json.loads(req.read()).get("items", [])
    except Exception as e:
        print(f"Erro stats: {e}")
        return []

def calcular_engajamento(stats):
    views = int(stats.get("viewCount", 0))
    likes = int(stats.get("likeCount", 0))
    comments = int(stats.get("commentCount", 0))
    return views + (likes * 5) + (comments * 10)

def main():
    print("Iniciando pesquisa YouTube...")
    data_limite = (datetime.now(timezone.utc) - timedelta(days=7)).strftime("%Y-%m-%dT%H:%M:%SZ")
    
    todos_videos = {}
    for termo in TERMOS:
        print(f"Buscando: {termo}")
        for v in buscar_videos(termo, data_limite):
            vid_id = v["id"]["videoId"]
            if vid_id not in todos_videos:
                todos_videos[vid_id] = {
                    "id": vid_id,
                    "titulo": v["snippet"]["title"],
                    "canal": v["snippet"]["channelTitle"],
                    "publicado": v["snippet"]["publishedAt"],
                    "url": f"https://youtube.com/watch?v={vid_id}",
                    "termo": termo
                }

    print(f"Total: {len(todos_videos)} vídeos encontrados")
    
    detalhes = buscar_estatisticas(list(todos_videos.keys()))
    for item in detalhes:
        vid_id = item["id"]
        if vid_id in todos_videos:
            stats = item.get("statistics", {})
            todos_videos[vid_id]["views"] = int(stats.get("viewCount", 0))
            todos_videos[vid_id]["likes"] = int(stats.get("likeCount", 0))
            todos_videos[vid_id]["comments"] = int(stats.get("commentCount", 0))
            todos_videos[vid_id]["engajamento"] = calcular_engajamento(stats)

    ranking = sorted(todos_videos.values(), key=lambda x: x.get("engajamento", 0), reverse=True)[:5]

    relatorio = f"# Pesquisa YouTube — {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n## Top 5 Vídeos\n\n"
    for i, v in enumerate(ranking, 1):
        relatorio += f"### {i}. {v.get('titulo')}\n"
        relatorio += f"- Canal: {v.get('canal')}\n"
        relatorio += f"- Views: {v.get('views', 0):,}\n"
        relatorio += f"- Likes: {v.get('likes', 0):,}\n"
        relatorio += f"- URL: {v.get('url')}\n\n"

    relatorio_path = os.path.join(OUTPUT_DIR, "pesquisa_tendencias.md")
    with open(relatorio_path, "w", encoding="utf-8") as f:
        f.write(relatorio)

    print(f"\nRelatório salvo em: {relatorio_path}\n")
    print(relatorio)

if __name__ == "__main__":
    main()
