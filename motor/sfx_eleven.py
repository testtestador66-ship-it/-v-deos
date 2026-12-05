# Efeitos sonoros reais pela API de Sound Effects do ElevenLabs, com biblioteca reaproveitável.
# Precisa de ELEVENLABS_API_KEY e acesso a api.elevenlabs.io.
# uso: python3 sfx_eleven.py sons.json
#   sons.json: {"chinelo_chao": ["rubber flip-flop slapping on a ceramic tile floor", 0.6],
#               "jornal_amassa": ["newspaper being crumpled angrily, close", 1.2]}
#   (descrição em inglês, curta e concreta; duração em segundos, de 0.5 a 22)
# Cada som é gerado UMA vez e guardado em /home/claude/-v-deos/sfx/lib/<nome>.wav.
# Se o arquivo já existe, é reaproveitado sem gastar crédito. Depois de gerar, faça commit da pasta sfx/lib.
# Saída: copia para ./sfx/<nome>.wav na pasta do vídeo, para o sfx.py do vídeo mixar.
import json, os, sys, subprocess, urllib.request, shutil
LIB = '/home/claude/-v-deos/sfx/lib'
os.makedirs(LIB, exist_ok=True); os.makedirs('sfx', exist_ok=True)
sons = json.load(open(sys.argv[1]))
KEY = os.environ.get('ELEVENLABS_API_KEY')
for nome, (desc, dur) in sons.items():
    alvo = f'{LIB}/{nome}.wav'
    if not os.path.exists(alvo):
        if not KEY: raise SystemExit(f'Falta {nome}.wav na biblioteca e não há ELEVENLABS_API_KEY.')
        req = urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128',
            data=json.dumps({'text': desc, 'duration_seconds': dur, 'prompt_influence': 0.6}).encode(),
            headers={'xi-api-key': KEY, 'Content-Type': 'application/json'})
        open('/tmp/_sfx.mp3', 'wb').write(urllib.request.urlopen(req, timeout=120).read())
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', '/tmp/_sfx.mp3', '-af',
            'silenceremove=start_periods=1:start_threshold=-50dB,loudnorm=I=-18:TP=-2',
            '-ar', '44100', '-ac', '1', alvo], check=True)
        print('gerado', nome)
    else:
        print('biblioteca', nome)
    shutil.copy(alvo, f'sfx/{nome}.wav')
