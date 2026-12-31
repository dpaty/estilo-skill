# estilo-skill

Skill unificada **estilo** para produção de vídeos verticais 9:16 (1080×1920).

## Modos incluídos
- **Modo A — Dark-Tech Didático 9:16 (Remotion, 30 fps):** estética obsidian, mockups vetoriais de celular/terminal, legendas em caixa alta, locução neural PT-BR (edge-tts), trilha lo-fi própria e masterização -16 LUFS.
- **Modo B — Editorial / Vox / Documentário de Arquivo / Colagem 9:16 (24 fps, 12–14 qps):** papel creme + carvão, fotos reais recortadas, marca-texto amarelo, caneta vermelha em mapas, curva cubic-bezier(0.82, 0, 0.3, 1) e camadas registradas.
- **Modo C — Tutorial Clean & Motion sobre Talking Head:** cards clean, insert-burst _swap_flash, concatenação FFmpeg sem vazamento de frame.
- **Modo D — Clonagem de Estilo por Referência:** medição quadro a quadro via yt-dlp, FFmpeg e OpenCV para gerar REGUA.md.

## Conteúdo
- SKILL.md — guia completo, autocontido e unificado (gatilho: estilo).
- 	emplates/ — 	heme.ts, 	ypes.ts, componentes Remotion (Backdrop, Captions, PhoneMockup, TerminalWindow) e scripts (generate_voice.py, generate_music.py).
- ssets/fonts/ — 7 fontes locais .woff2 (Anton, Archivo, Archivo Black, Caveat, JetBrains Mono).
- ssets/sfx/ — 16 efeitos sonoros .wav leves (Dark-Tech + Editorial/Papel).
- ssets/reference_storyboard.jpg — referência visual aprovada do modo Dark-Tech.

## Instalação em qualquer PC (Windows PowerShell)
`powershell
git clone https://github.com/dpaty/estilo-skill.git "$env:USERPROFILE\.gemini\config\skills\estilo"
`

## Atualizar
`powershell
git -C "$env:USERPROFILE\.gemini\config\skills\estilo" pull
`

## Dependências locais (sob demanda por projeto)
- Node.js + Remotion
- FFmpeg / FFprobe no PATH
- Python 3.12+ (pip install edge-tts numpy scipy soundfile pillow; opcional: aster-whisper, opencv-python, yt-dlp)
