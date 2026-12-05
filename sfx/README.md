# Biblioteca de efeitos sonoros reais

- `lib/<nome>.wav`: efeitos reais (44,1 kHz mono, normalizados). Reaproveite antes de gerar novos.
- Para gerar novos: `python3 /home/claude/-v-deos/motor/sfx_eleven.py sons.json` (ElevenLabs Sound Effects).
- Sem chave: o MaAn gera no app do ElevenLabs (Efeitos sonoros) e manda os mp3; corte com ffmpeg, normalize e salve aqui com nome descritivo (ex.: `porta_range.wav`, `chinelo_chao.wav`).
- Faça commit dos arquivos novos para a próxima execução já ter.
