#!/usr/bin/env python3
"""Coleta Shorts do nicho pela API oficial do YouTube e grava pesquisa/nicho.csv.
Chave: variavel YOUTUBE_API_KEY, ou segredo de rede do ambiente (host www.googleapis.com,
cabecalho X-Goog-Api-Key). A chave nunca e impressa nem gravada.
Cota: search custa 100 unidades, o resto custa 1. O padrao gasta cerca de 5.000 das 10.000 por dia."""
import os, sys, csv, json, re, time, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timedelta, timezone
from statistics import median
AQUI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get('NICHO_CACHE', '/tmp/nicho_cache'); os.makedirs(CACHE, exist_ok=True)
LIMITE = int(os.environ.get('NICHO_COTA', 8000)); gasto = 0
TERMOS = ['toda mãe', 'toda vó', 'pai quando', 'irmão mais velho', 'infância brasileira', 'animação humor família', 'coisas de mãe', 'todo filho']
AGORA = datetime.now(timezone.utc)

def api(rota, custo=1, **p):
    global gasto
    q = urllib.parse.urlencode(sorted(p.items()))
    arq = os.path.join(CACHE, re.sub(r'\W+', '_', rota + '_' + q)[:180] + '.json')
    if os.path.exists(arq): return json.load(open(arq))
    if gasto + custo > LIMITE: raise SystemExit(f'Parei em {gasto} unidades para respeitar a cota. Rode de novo amanha: o que ja veio fica guardado.')
    h = {'Accept': 'application/json'}
    h['X-Goog-Api-Key'] = os.environ.get('YOUTUBE_API_KEY') or 'preenchida-pelo-ambiente'
    try: d = json.load(urllib.request.urlopen(urllib.request.Request(f'https://www.googleapis.com/youtube/v3/{rota}?{q}', headers=h), timeout=30))
    except urllib.error.HTTPError as e:
        corpo = json.loads(e.read() or b'{}').get('error', {})
        if rota in ('commentThreads', 'playlistItems') and e.code in (403, 404): return {'items': []}
        raise SystemExit(f'Erro {e.code} em {rota}: {corpo.get("message", "")}')
    gasto += custo; json.dump(d, open(arq, 'w')); return d

def seg(s):
    m = re.fullmatch(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', s or '')
    return sum(int(x or 0) * k for x, k in zip(m.groups(), (86400, 3600, 60, 1))) if m else 0
lotes = lambda l: [l[i:i + 50] for i in range(0, len(l), 50)]
def detalhes(ids):
    return [v for b in lotes(ids) for v in api('videos', part='snippet,contentDetails,statistics', id=','.join(b), maxResults=50)['items']]

def main():
    dia = AGORA.replace(hour=0, minute=0, second=0, microsecond=0); ids = {}
    for t in TERMOS:
        for j in range(3):                      # 3 janelas de 30 dias
            for ordem in ('viewCount', 'relevance'):
                r = api('search', 100, part='id', q=t, type='video', videoDuration='short', relevanceLanguage='pt', regionCode='BR', order=ordem, maxResults=50,
                        publishedAfter=(dia - timedelta(30 * (j + 1))).strftime('%Y-%m-%dT%H:%M:%SZ'), publishedBefore=(dia - timedelta(30 * j)).strftime('%Y-%m-%dT%H:%M:%SZ'))
                for i in r.get('items', []): ids.setdefault(i['id']['videoId'], t)
    def pt(v):
        l = (v['snippet'].get('defaultAudioLanguage') or v['snippet'].get('defaultLanguage') or '').lower()
        return l.startswith('pt') if l else bool(re.search(r'[ãõç]|\b(mãe|vó|pai|irmão|quando|que|não|todo|toda)\b', v['snippet']['title'].lower()))
    vs = [v for v in detalhes(list(ids)) if 0 < seg(v['contentDetails'].get('duration')) <= 60 and pt(v)]
    canais = sorted({v['snippet']['channelId'] for v in vs}); C = {}
    for b in lotes(canais):
        for c in api('channels', part='statistics,contentDetails', id=','.join(b), maxResults=50)['items']: C[c['id']] = c
    med = {}                                    # mediana dos Shorts recentes do proprio canal (3 dias ou mais)
    for c in canais:
        up = C.get(c, {}).get('contentDetails', {}).get('relatedPlaylists', {}).get('uploads')
        if not up: continue
        it = api('playlistItems', part='contentDetails', playlistId=up, maxResults=50).get('items', [])
        ok = [(v['id'], int(v['statistics'].get('viewCount', 0))) for v in detalhes([i['contentDetails']['videoId'] for i in it])
              if 0 < seg(v['contentDetails'].get('duration')) <= 60 and (AGORA - datetime.fromisoformat(v['snippet']['publishedAt'].replace('Z', '+00:00'))).days >= 3] if it else []
        med[c] = ok
    with open(os.path.join(AQUI, 'nicho.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow('id,titulo,canal,canal_id,inscritos,data,duracao_s,views,curtidas,comentarios,capa,termo,idade_dias,views_por_dia,mediana_canal,n_canal,vezes_mediana,acerto'.split(','))
        for v in vs:
            s, e = v['snippet'], v['statistics']; c = s['channelId']; n = int(e.get('viewCount', 0))
            idade = max((AGORA - datetime.fromisoformat(s['publishedAt'].replace('Z', '+00:00'))).total_seconds() / 86400, .1)
            outros = [x for i, x in med.get(c, []) if i != v['id']]; m = median(outros) if len(outros) >= 8 else None
            x = round(n / max(m, 1), 2) if m is not None else ''
            w.writerow([v['id'], s['title'], s['channelTitle'], c, C.get(c, {}).get('statistics', {}).get('subscriberCount', ''), s['publishedAt'], seg(v['contentDetails']['duration']), n, e.get('likeCount', ''), e.get('commentCount', ''),
                        s['thumbnails'].get('high', {}).get('url', ''), ids.get(v['id'], ''), round(idade, 1), round(n / idade), m if m is not None else '', len(outros), x, int(x != '' and x > 5)])
    top = sorted(csv.DictReader(open(os.path.join(AQUI, 'nicho.csv'))), key=lambda r: -float(r['vezes_mediana'] or 0))
    com = {r['id']: [{'texto': k['snippet']['topLevelComment']['snippet']['textDisplay'], 'curtidas': k['snippet']['topLevelComment']['snippet']['likeCount']}
           for k in api('commentThreads', part='snippet', videoId=r['id'], order='relevance', maxResults=50, textFormat='plainText').get('items', [])] for r in top[:20] if r['acerto'] == '1'}
    json.dump(com, open(os.path.join(CACHE, 'comentarios_top20.json'), 'w'), ensure_ascii=False, indent=1)
    print(f'{len(vs)} Shorts, {len(canais)} canais, {sum(r["acerto"] == "1" for r in top)} acertos (mais de 5x a mediana do canal). Cota gasta: {gasto}.')
if __name__ == '__main__': main()
