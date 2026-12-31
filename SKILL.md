---
name: estilo
description: "Sistema unificado Estilo para produção de vídeos verticais 9:16 (1080x1920): Modo Dark-Tech Didático em Remotion (estética obsidian, mockups vetoriais de celular/terminal, legendas em caixa alta com destaque colorido, locução neural PT-BR, trilha lo-fi e masterização -16 LUFS), Modo Editorial / Vox / Documentário de Arquivo / Colagem em Camadas (papel creme e carvão, 12-14 qps, fotos reais recortadas com borda branca, marca-texto amarelo, caneta vermelha em mapas, curva cubic-bezier(0.82, 0, 0.3, 1)), Modo Tutorial Clean / Motion sobre Talking Head (cards clean, insert-burst com flash de desfoque, concatenação FFmpeg) e Clonagem de Estilo a partir de vídeo de referência (yt-dlp + medição quadro a quadro). Use sempre que o usuário pedir 'estilo', 'no estilo', 'no padrão estilo', criar, clonar, reeditar ou transformar um vídeo vertical 9:16 (Reels, Shorts, TikTok) didático, tech, explicador Vox, documentário de arquivo ou colagem."
---

# Estilo — Sistema Unificado de Vídeos Verticais 9:16 (`1080×1920`)

Skill única e autocontida que unifica:
1. **Padrão Dark-Tech Didático 9:16 (Remotion)** — consolidado com templates, fontes, SFX, trilha lo-fi e locução neural PT-BR. Referência visual aprovada: [reference_storyboard.jpg](./assets/reference_storyboard.jpg).
2. **Gramática Editorial / Vox / Documentário de Arquivo / Colagem em Camadas** — consolidada a partir de `paullabs/edit-labs-ai` e da análise do vídeo-referência (roteiro viral em 4 batidas, papel creme + carvão, 12–14 qps, curva `cubic-bezier(0.82, 0, 0.3, 1)`, fotos reais recortadas e portões de qualidade).
3. **Motion Clean / Talking Head & Insert-Burst** — overlays, cards limpos, gráficos de curva e concatenação segura em FFmpeg.
4. **Clonagem de Estilo por Referência** — medição técnica de qualquer vídeo (`yt-dlp` + OpenCV/FFmpeg) para gerar `REGUA.md` e reproduzir a gramática sem copiar mídia de terceiros.

Backup oficial e portabilidade: repositório privado `https://github.com/dpaty/estilo-skill`.

---

## 1. Regras Universais de Produção (Portões e Combinados)

Valem para **todos** os modos:

1. **Poucas perguntas, todas fáceis:** No máximo **3 a 4 perguntas de múltipla escolha** no início, com a opção recomendada primeiro. **Nunca** peça especificação técnica ao usuário (fps, codec, LUFS, margens, tamanho de fonte e curvas são decisão desta skill).
2. **Pule o que já foi respondido** no pedido e reaproveite decisões no projeto.
3. **Quadro-chave antes do vídeo inteiro:** Sempre renderize e mostre **1 quadro-chave** (ou folha de contato inicial) no estilo final antes de produzir ou renderizar o vídeo completo. Corrigir no quadro-chave custa segundos; no vídeo pronto, custa o projeto inteiro.
4. **Voz primeiro; legenda por último (no Modo B/C):**
   - A animação nasce dos timestamps reais palavra a palavra (`WordBoundary` ou `faster-whisper`).
   - Em projetos com cortes, B-roll ou motion sobre vídeo (Modos B/C), a **legenda queimada entra sempre por último**, depois de imagem, cortes e som fechados, para não refazer janelas ao ajustar edições.
   - No Modo A (Remotion), as legendas são geradas automaticamente a partir de `src/timings.json` e validadas no QA visual antes do render final.
5. **Real primeiro (evidência antes de estética):**
   - Fotos reais licenciadas (Wikimedia Commons, NASA Earth Observatory, Smithsonian, Archive.org, Pexels), mapas reais e objetos fotografados têm prioridade sobre ilustrações genéricas.
   - **Nunca gere por IA o rosto de pessoa real nomeada.** Use apenas foto real licenciada. Pessoa anônima pode ser fictícia/sem rosto identificável.
   - Registre origem, autor e licença de toda mídia externa em `CREDITOS.md` do projeto (incluindo linha pronta de atribuição para CC BY / CC BY-SA).
6. **Crédito e gerações pagas só com "pode" explícito:** Antes de gerar imagem/vídeo/voz paga ou baixar pacotes grandes, informe quantidade, tamanho/origem e custo estimado e espere confirmação. Imagem aprovada não autoriza vídeo.
7. **Zero marca d'água de terceiros** e revisão humana nos portões: a aprovação do usuário prevalece sobre qualquer métrica de agente (apenas falhas técnicas medidas bloqueiam).
8. **Não apagar às cegas em projetos ativos:** Ao descartar takes/arquivos durante uma edição, mova para `_removidos/` dentro do projeto.
9. **Escuta humana sempre declarada:** Scripts medem LUFS, dBFS e sincronismo, mas não escutam áudio. Ao entregar, avise que a revisão auditiva final humana permanece pendente.

### Perguntas Iniciais (padrão rápido)
Pule as que o usuário já respondeu:
1. **Qual modo visual?**
   - Dark-Tech Didático 9:16 (Remotion) *(recomendado para IA, apps, código e tech)*
   - Editorial / Vox / Documentário de Arquivo / Colagem *(recomendado para história, ciência, curiosidades, "por que X acontece?")*
   - Motion Clean / Talking Head & Insert-Burst *(para cortes de podcast/entrevista ou vídeos falados)*
   - Clonar um vídeo de referência *(informe o link ou arquivo)*
2. **Qual é a base?** Um tema/ideia para roteirizar · Roteiro pronto · Áudio/narração gravada · Vídeo bruto para editar.
3. **Duração alvo:** 30 s *(recomendado)* · 45–60 s · 75–90 s (didático completo em 10 cenas).
4. **Voz:** Locução neural PT-BR (`pt-BR-AntonioNeural`, grátis via `edge-tts`) *(recomendado)* · Minha própria voz/arquivo · Sem voz (só imagem, trilha e SFX).

---

## 2. Matriz de Escolha de Modo

| Modo | Quando usar | Resolução / FPS / Cadência | Loudness final | Engine principal |
| --- | --- | --- | --- | --- |
| **A — Dark-Tech Didático** | IA, apps, código, automações, SaaS, reviews de ferramentas | `1080×1920` · `30 fps` contínuo | **`-16 LUFS`** | Remotion + TypeScript |
| **B — Editorial / Vox / Arquivo / Colagem** | História, geopolítica, ciência, "por que/como funciona", anatomia em camadas | `1080×1920` · `24 fps` (**desenho 12 qps**) ou `28 fps` (**14 qps**) | **`-14 LUFS`** (com voz) / **`-20 LUFS`** (sem voz) | Remotion ou Python/PIL + FFmpeg |
| **C — Tutorial Clean / Talking Head** | Cortes de podcast, entrevista, aula, vídeo falado com cards e gráficos | `1080×1920` · `24` ou `30 fps` (step `12 qps` nos inserts) | **`-14 LUFS`** (preservando fala original) | Concatenação FFmpeg + overlays |
| **D — Clonagem de Referência** | Reproduzir a gramática de um reel/short específico | Espelhada da `REGUA.md` medida | Conforme o modo escolhido | `yt-dlp` + FFmpeg + OpenCV/PIL |

---

## 3. Fórmula de Roteiro Viral e Estrutura Didática

### 3.1 Estrutura Viral de 4 Batidas (Reels/Shorts/TikTok)
Aplicável a todos os modos, especialmente em 20–60 s:
1. **Contradição / Fato Absurdo (0–3 s):** 1ª frase curta (≤ 14 palavras). Gancho de **voz + imagem** juntos. *Teste obrigatório:* os primeiros 3 segundos **sem som** ainda prendem?
2. **Pergunta que martela:** *"Como é que…?"*, *"Por que…?"* ou *"O que realmente aconteceu…?"* — abre o loop de curiosidade antes de dar o contexto.
3. **Desenvolvimento causal por evidências:** Uma única cadeia causal (`entrada → objeto → ação → consequência`). Todo número tem fonte confiável (2 fontes ou fonte primária) e vem acompanhado de uma **referência do dia a dia**. **Conte palavras *faladas*** (ex.: `"1929"` é 1 palavra escrita e 6 faladas).
4. **Fecho / Pergunta final + CTA:** Fecha o loop com impacto e chama para a ação (comentar palavra-chave, salvar ou seguir).

### 3.2 Estrutura Didática Completa em 10 Cenas (`s01`–`s10`, padrão Modo A)
1. **`s01` Gancho:** Promessa clara + badge de impacto (ex.: gratuita, open-source, novidade).
2. **`s02` Prova social + revelação:** Números ou autoridade + nome oficial da ferramenta/tema + fonte/URL.
3. **`s03` Hub / ecossistema:** Diagrama conectando o núcleo às ferramentas ou plataformas compatíveis.
4. **`s04` Demo simples:** Prompt/entrada curta + resultado ao vivo.
5. **`s05` Demo avançada:** Fluxo multi-etapas automatizado (Terminal + PhoneMockup sincronizados).
6. **`s06` Arquitetura / diferencial técnico:** Snippet de código/JSON + conexões com agentes ou módulos.
7. **`s07` Comparativo de 2 colunas:** Dois modos/opções alternando destaque luminoso (rápido vs completo, antes vs depois).
8. **`s08` Métrica / prova visual:** Matriz LED ou gráfico + contador gigante (`0% → +99%`).
9. **`s09` Benefício prático:** Paralelismo e economia real de tempo/dinheiro.
10. **`s10` CTA interativo:** Comentário digitando palavra-chave → banner de DM com link → botão `SEGUIR` → 3 cards equilibrados de valor (`Ferramentas`, `Prompts`, `Skills`).

Ao clonar um vídeo existente, transcreva o áudio original, preserve 100% do sentido, exemplos e progressão didática, e reescreva as frases de forma natural em PT-BR.

---

## 4. Modo A — Design System Dark-Tech 9:16 (Remotion)

- **Formato:** `1080×1920` (9:16), `30 fps`, codec `h264`, `-crf 18`, loudness final `-16 LUFS`.
- **Atmosfera:** Fundo obsidian (`#070B12` → `#0D1524`), grid técnico de pontos com deriva vertical suave, dois glows radiais dinâmicos por cena, vinheta discreta nas bordas, barra de progresso fina no topo (`top: 56px`), etiqueta mono no canto superior esquerdo e **zero marca d'água de terceiros**.

### 4.1 Paleta de Cores (`COLORS`)

| Token | Hex / RGBA | Uso principal |
| --- | --- | --- |
| `bgDeep` | `#070B12` | Fundo principal (topo/base) |
| `bgMid` | `#0D1524` | Gradiente central do fundo |
| `bgSurface` | `#111A2B` | Superfícies elevadas e headers |
| `bgCard` | `rgba(13, 21, 36, 0.86)` | Cards translúcidos com borda sutil |
| `bgCardSolid` | `#0E1729` | Cards sólidos/ícones |
| `bgTerminal` | `#090E18` | Fundo de janelas de código/terminal |
| `borderSubtle` | `rgba(148, 163, 184, 0.16)` | Divisores e contornos padrão |
| `borderStrong` | `rgba(248, 250, 252, 0.18)` | Bordas de destaque / legendas |
| `emerald` / `emeraldDeep` | `#3DDC84` / `#22C55E` | Sucesso, Android, bateria, checks, CTA ativo |
| `amber` / `amberBright` | `#F59E0B` / `#FBBF24` | Título herói, estrelas, modo veloz, destaque quente |
| `cyan` | `#38BDF8` | Integrações, protocolo, conectores, dados técnicos |
| `violet` / `violetBright` | `#A855F7` / `#C084FC` | Modo avançado/completo, IA planejadora |
| `white` | `#F8FAFC` | Texto principal e legendas |
| `slate` / `slateDim` | `#94A3B8` / `#64748B` | Texto secundário, labels mono |
| `red` | `#EF4444` | Alertas/erro ou traffic-light dot |

**Pares de acento por cena (`SCENE_ACCENTS` — `primary` + `secondary`):**
- Abertura / hook: `emerald` + `cyan`
- Revelação / título herói: `amber` + `emerald`
- Ecossistema / integrações: `cyan` + `emerald`
- Demo prática / app: `emerald` + `amber`
- Avançado / comparativo: `amber` + `violet`
- Dados / benchmark: `emerald` + `cyan`
- CTA final: `amber` + `emerald`

### 4.2 Tipografia Local (`./assets/fonts/`)
Todas as fontes já vêm incluídas em `./assets/fonts/` (copie para `public/fonts/` do novo projeto):
- `anton-400.woff2` → `"Anton"` (display de alto impacto / contadores gigantes)
- `archivoblack-400.woff2` → `"Archivo Black"` (headlines e legendas `44px`)
- `archivo-400.woff2`, `archivo-600.woff2` → `"Archivo"` (interface de cards, listas e UI de celular)
- `jbmono-400.woff2`, `jbmono-700.woff2` → `"JetBrains Mono"` (terminal, JSON, badges, URLs, etiqueta do topo)
- `caveat-700.woff2` → `"Caveat"` (anotação manuscrita quando necessária)

Sempre carregue via `@font-face` envolvendo o root com `delayRender("Loading fonts")` aguardando `document.fonts.ready` (fallback timeout `4000ms`) para evitar flash de fonte no render headless.

### 4.3 Layout e Zonas Seguras (`LAYOUT`)
```text
y: 0..56     Margem superior livre
y: 56..61    Barra de progresso fina (left/right: 56px, height: 5px)
y: 84..120   Etiqueta mono discreta (ex.: "TECH • AI") + spark geométrico no canto direito
y: 150       Linha horizontal sutil + cantoneiras (corner brackets)
y: 180..1460 ÁREA SEGURA PRINCIPAL DOS MOTION GRAPHICS (x: 56..1024, largura 968px)
y: 1540..1700 ÁREA DAS LEGENDAS (bottom: 240px, maxWidth: 940px)
y: 1780      Linha horizontal inferior sutil + cantoneiras
y: 1780..1920 Zona de respiro inferior para UI do Reels/Shorts/TikTok
```

### 4.4 Regra de Ouro de Animação e Templates Inclusos
- **Progresso relativo obrigatório:** Toda animação usa `p = frame / durationFrames` (nunca números de frame fixos), adaptando-se automaticamente a qualquer `src/timings.json`.
- **`SceneWrapper`:** Entrada em `6` frames (`opacity: 0 → 1`, `scale: 0.975 → 1`), saída em `6` frames (`opacity: 1 → 0`, `scale: 1 → 1.018`). Primeira cena inicia em `opacity: 1`; última mantém `opacity >= 0.92`.
- **Helpers (`theme.ts`):** `seg(p, start, end)`, `easeOutCubic`, `easeOutQuint`, `easeInOutCubic`, `easeOutBack`, `formatK(n)`.
- **Captions:** Pop spring (`damping: 14, stiffness: 260, mass: 0.7`), `translateY: 18px → 0`, `scale: 0.92 → 1`, fundo `rgba(6, 10, 18, 0.84)`, `borderRadius: 22`, `backdropFilter: blur(12px)`, `Archivo Black 44px`, caixa alta com `KEYWORD_COLORS`.

**Templates prontos em `./templates/`:**
- [theme.ts](./templates/theme.ts) — paleta, `ACCENT_HEX`, `SCENE_ACCENTS`, `FONTS`, `LAYOUT`, `FONT_FACE_CSS` e helpers.
- [types.ts](./templates/types.ts) — `TimingsData`, `SceneTiming`, `CaptionChunk`, `SceneProps`.
- [Backdrop.tsx](./templates/components/Backdrop.tsx) — fundo animado com `topLabel` configurável.
- [Captions.tsx](./templates/components/Captions.tsx) — legendas em caixa alta com pop spring e destaque colorido.
- [PhoneMockup.tsx](./templates/components/PhoneMockup.tsx) — smartphone Android vetorial (`12:30`, câmera punch-hole, brilho, `tap` ripple).
- [TerminalWindow.tsx](./templates/components/TerminalWindow.tsx) — terminal dark com botões traffic-light, badge e corpo monospace.
- [generate_voice.py](./templates/tools/generate_voice.py) — síntese neural PT-BR (`pt-BR-AntonioNeural`), `WordBoundary`, camada fonética e geração de `src/timings.json`.
- [generate_music.py](./templates/tools/generate_music.py) — trilha lo-fi dark-tech própria (`104 BPM`, sem Content ID).

**Gramática das 10 cenas reutilizáveis:**
1. Badge + Pill → Mockup Hero (spring + dispositivo com ação de IA).
2. Card Fonte/Repositório + Título Cinético (métricas rolando + título âmbar + URL em pill).
3. Hub Central + Conectores SVG Bezier (linhas tracejadas animadas + pacotes viajando para 3 cards).
4. Split Terminal + Dispositivo (prompt digitado + resultado ao vivo com `tap` ripple + zoom na resposta).
5. Escalada de Níveis + Stepper Multi-etapas (3 barras crescentes → 4 fases automáticas).
6. Editor de Código/Config → Arquitetura (JSON/código com syntax highlight + curvas glowing para nós).
7. Comparativo 2 Colunas (alternância de destaque luminoso entre 1ª e 2ª metades).
8. Matriz LED `10×5` + Contador Gigante (blocos acendendo em esmeralda enquanto `%` sobe).
9. Paralelismo + Economia de Tempo (4 cards virando checkmarks + headline âmbar).
10. CTA Interativo (comentário com palavra-chave → banner DM com link → `SEGUIR` → `✓ SEGUINDO` → 3 cards equilibrados).

---

## 5. Modo B — Editorial / Vox / Documentário de Arquivo / Colagem 9:16

Baseado na Style Bible da Vox e na gramática medida do `edit-labs-ai`. Ideal para explicar história, ciência, economia, geopolítica, "por que X acontece?" ou como algo funciona por dentro.

### 5.1 As 10 Regras de Ouro
1. **Uma cadeia causal, um eixo, um herói dominante:** Cada plano tem **1 objeto/evidência principal** ocupando **45–65% da área útil** (≥ `600 px` no `1080×1920`). No vertical, no máximo **2 elementos ativos por quadro** fora a legenda.
2. **Partes no papel creme, ação no escuro carvão:** Apresente peças, fatos e contexto no papel creme (`#DEDBCB` / `#EDE8CB` / `#F7F6ED`); na virada dramática ou na ação, escureça para carvão (`#232325` / `#0C0C0C`) com vinheta (~30 quadros ou por área com `papel_area`).
3. **Um único acento saturado por cena (proporção 80/15/5):**
   - **80% neutros** (papel, branco, cinza, carvão)
   - **15% massa escura** (foto P&B, recorte, painel)
   - **5% acento funcional:** amarelo marca-texto (`#F0DD36` / `#DBD653`), vermelho caneta/ação (`#C94850` / `#E63946`), azul editorial (`#2E82F7`) ou verde dado (`#31C25B`). Nunca mais de 3 cores vivas no vídeo; na mesma cena, apenas 1 acento protagonista.
4. **Mundo maior que a tela + câmera com intenção:** Os objetos vivem num canvas amplo e a câmera viaja por ele.
   - No **Explicador Vox**, a câmera fica **parada durante a ação** e só se move em beats (empurrão 12–20 quadros, recuo ~32 quadros, mergulho).
   - No **Documentário/Colagem**, admite deriva lenta (`0,3–0,8%/s` ou ×1,02–1,04 por plano) com **paralaxe** (fundo `0,94×`, primeiro plano desfocado `1,22–1,28×`).
   - **Nunca** aproxime a câmera e dê zoom no objeto ao mesmo tempo.
5. **Cadência artesanal (12–14 qps):** Renderize em `24 fps` com desenho, boil e grão presos num único relógio de **`12 qps`** (ou `28 fps` com `14 qps` em colagem de história). Boil sutil (`≤ 1 px` na tela, ~`3,5` trocas/s). Transições continuam fluidas e o 1º desenho após um corte é **sempre nítido** (zero rastro de câmera atravessando corte).
6. **Sincronia antecipada:** A imagem chega **`-0,18 s`** antes da palavra-âncora (faixa `-0,60 s` a `+0,27 s`; nunca mais de `+0,27 s` atrasada). Mantenha **2 a 4 eventos por frase** (piso de 1 evento a cada ~2 s).
7. **Curvas de movimento profissionais:**
   - **Entradas e transições de impacto (referência do vídeo):** `cubic-bezier(0.82, 0, 0.3, 1)` — arranque rápido e desaceleração suave sem tranco.
   - **Pousos editoriais (Style Bible):** `cubic-bezier(0.20, 0.80, 0.20, 1.00)`.
   - Entradas curtas: elemento pequeno `6–10` quadros, herói `30–40` quadros, saída `10` quadros. **Proibido:** curva linear, bounce elástico exagerado e animação letra-a-letra em tipografia editorial.
8. **Hold legível mínimo:** Todo estado resolvido fica **`≥ 1,2 s`** na tela (mínimo absoluto `1,0 s`) antes da próxima troca. O estado final tem cauda de `0,6–1,0 s` após a voz.
9. **Materialidade física e sombras por altura:**
   - Fotos P&B reais recortadas com borda branca/creme irregular (`2–8 px` em 1080p), leve textura halftone/xerox (`8–18%`), grão fino global (`4–8%`), vinheta leve (`3–6%`) e aberração cromática mínima (`0,5–1,5 px` apenas em arquivo/transição).
   - **Marca-texto amarelo:** varredura da esquerda para a direita em `~0,4 s`, sincronizada com a palavra citada.
   - **Caneta vermelha:** traço contínuo desenhando círculo duplo, seta ou rota em mapa real (ex.: NASA/Natural Earth), com a câmera seguindo a ponta.
   - **Sombras sempre da mesma direção, diferenciadas por altura:**
     - Papel fino / etiqueta: `dy 6, blur 14, opacidade 0.15`
     - Cartão / foto: `dy 11, blur 24, opacidade 0.17`
     - Objeto alto: `dy 20, blur 32, opacidade 0.20`
     - Fita crepe: `dy 3, blur 9, opacidade 0.11`
     - Overlay sobre vídeo: `dy 14, blur 26, opacidade 0.42`
10. **Texto mínimo com suporte físico e zona segura:**
    - Zona segura Reels/TikTok/Shorts: **`x: 80–960, y: 260–1420`**. Respiro interno `≥ 40 px`. Papel, fita e primeiro plano desfocado podem sangrar na borda; **palavras, números e rostos nunca**.
    - Máximo **2 textos por plano** (≤ 3 palavras cada), sempre presos a um suporte (etiqueta amarela, fita crepe, cartão, placa). Única exceção sem suporte: **palavra-camada gigante** entre fundo e sujeito (70–90% da largura, sujeito cobre 10–25% sem esconder letra/dígito crítico).
    - Altura mínima de maiúscula em 1080 de largura: rótulo **`36–48 px`** (mínimo `32 px`), título **`66–69 px`** (ou `50–65 px` de maiúscula no card).
    - Máximo **3 famílias tipográficas** por vídeo: serifa pesada (títulos/etiquetas), grotesca pesada condensada (palavras-chave), manuscrito em caixa alta ou mono técnica (anotações/dados).

### 5.2 Sub-registros do Modo B (nunca repita o mesmo em cenas vizinhas!)
1. **Mesa de Pesquisa / Scrapbook:** Top-down assimétrico, papel pontilhado/quadriculado, fita crepe bege (`#BFBBAE`), clipe metálico, notas em amarelo.
2. **Infográfico Limpo (`vox-clean`):** Fundo `#F7F6ED`, ~70–85% vazio limpo, foto P&B recortada com meio-tom, dados em cor chapada, linhas finas de chamada.
3. **Documentário Retrô (tempero — 1 cena por vídeo):** Moldura de TV CRT, scanlines leves, fósforo âmbar/amarelo para aberturas de capítulo ou arquivos históricos.
4. **Camadas Registradas (para "o que tem por dentro"):** Um único objeto central que muda internamente — `levanta` (peça descola e sai girando), `janela` (buraco de papel rasgado), `descasca` (borda rasgada atravessa a camada), `aba` (abre como porta/livro), `explode` (vista explodida), e **fecha voltando tudo ao lugar em ordem inversa**.
5. **Colagem de História (sem voz por padrão, 20–32 s):** Fotos reais de época em escala real (ex.: régua `10 px = 1 cm`), caneta vermelha traçando rotas/medidas, legenda curta em tira de papel em `y: 1320` (`≤ 8` palavras, `*destaque*` em vermelho) e carimbos caindo na batida da trilha.

### 5.3 Profundidade em 3 Camadas (evita visual "poluído" ou "slide")
*"Poluído" não é excesso de elementos — é peso igual em tudo.*
- **Fundo (D0–D1):** Papel/cenário em cinza e baixo contraste.
- **Plano do sujeito (D2–D3):** Um único sujeito nítido, contraste máximo e cor de acento + fita/clipe/seta cruzando a borda dele.
- **Primeiro plano (D4):** Elemento periférico desfocado (`blur 6–10 px`) e cortado pela borda, dando sensação de profundidade física.

**O que mata o Modo B (proibido):** neon, glow, bloom, 3D plástico, gradientes SaaS, cards ultra-arredondados, sombras iguais em tudo, clip-art vetorial amador, 2 acentos saturados competindo e texto solto sem suporte.

---

## 6. Modo C — Tutorial Clean & Motion sobre Talking Head

1. **Estética Clean / Tutorial (inspirada no vídeo-referência):**
   - Fundo azul royal (`#0B3FD1` → `#1E5CE6`) ou off-white limpo (`#F4F7FC`) com cards estilo UI macOS/browser limpos, sombras suaves, indicadores de progresso/checklist e gráficos de curvas (`cubic-bezier(0.82, 0, 0.3, 1)`).
   - Ideal para explicar processos, rankings, comparações de antes/depois ou tutoriais falados com câmera na pessoa.
2. **Regras para Talking Head (cortes de podcast/entrevista):**
   - **Abertura sempre no rosto:** Nunca comece o frame 0 com cutaway cobrindo quem fala; no 1º segundo, use no máximo overlay transparente.
   - **Vertical nunca divide a tela:** Um único crop rastreando quem fala.
   - **Cobertura equilibrada:** Mire em **65–75%** de motion/B-roll/inserts, mantendo **≥ 1 s de rosto real** entre blocos de cutaway.
   - **Insert-burst (`_swap_flash`):** Quando a fala cita 2–3 provas em sequência (pessoa → logo → documento), troque dentro da mesma cutaway usando blur gradual + flash branco suave + resolve (em vez de abrir 3 cutaways separadas).
   - **Concatenação FFmpeg obrigatória:** Monte a base de vídeo concatenando blocos discretos (`[gap_fonte][shot1][gap_fonte][shot2]`) com `concat`, **nunca** `overlay=...:enable='between(t,...)'` encadeado (evita vazamento de 1 frame cru no corte).
   - **Legenda por último + respeito ao áudio original:** Preserve a fala original; mascare palavrões na legenda queimada (`p*rra`) deixando o áudio intacto; verifique sincronia por conteúdo e MD5 do áudio quando não houver mixagem.

---

## 7. Modo D — Clonagem de Qualquer Estilo de Referência (`yt-dlp`)

Quando o usuário enviar um link ou arquivo de vídeo para clonar o estilo:
1. **Baixar em pasta temporária** (se for URL): `yt-dlp -f "bv*[height<=1080]+ba/b" -o "ref/ref.%(ext)s" "<URL>"` (confira com `ffprobe`).
2. **Transcrever fala** com timestamps palavra a palavra (`faster-whisper` local ou legendas do vídeo).
3. **Medir a referência quadro a quadro** e salvar em `REGUA.md`:
   - **Cortes e ritmo:** cortes secos por 10 s, duração mediana de planos, eventos por 10 s, atraso/antecipação da imagem vs palavra.
   - **Cadência:** diferença média entre quadros (detectar 12 qps / 14 qps / 24 qps / 30 qps e holds).
   - **Paleta (k-means 6 cores):** cor do fundo, % massa escura, cor e % de acento saturado.
   - **Tipografia e ocupação:** altura de maiúscula em `%` do lado curto, quantidade de textos por plano, área ocupada vs espaço negativo.
   - **Áudio:** loudness (`ffmpeg -af ebur128` / `volumedetect`) e distância voz vs trilha.
4. **Inspecionar frames-chave** (contact sheet) e definir qual combinação de Modo A/B/C reproduz melhor a gramática.
5. **Validar 1 quadro-chave** no estilo novo antes de montar o vídeo inteiro. **Nunca** reutilize vídeo, imagem ou áudio de terceiros da referência.

---

## 8. Pipeline de Áudio, Voz Neural, Trilha, SFX e Masterização

### 8.1 Dependências Portáteis (qualquer PC)
- **Node.js + Remotion** (criado sob demanda no projeto; não guardar `node_modules` na skill).
- **FFmpeg / FFprobe** no `PATH`.
- **Python 3.12+** com: `pip install edge-tts numpy scipy soundfile pillow` (opcional: `faster-whisper` e `opencv-python` para transcrição/medição de referência; `yt-dlp` para downloads de referência).

### 8.2 Locução Neural PT-BR (`./templates/tools/generate_voice.py`)
- **Voz:** `pt-BR-AntonioNeural` (opção feminina/grave conforme tema; para assunto pesado prefira timbre mais grave/estúdio).
- **Ritmo:** `RATE = "+22%"` (~75–85 s para ~230 palavras no formato Reels/Shorts).
- **Tom:** `PITCH = "+0Hz"` · **Boundary:** `boundary="WordBoundary"` (cacheado em `public/audio/boundaries.json`).
- **Silêncios:** trim RMS suave abaixo de `-45 dB`, preservando `0.05 s` antes e `0.08 s` depois de cada fala; `GAP_SEC = 0.16 s` entre cenas; `TAIL_PAD_SEC = 0.60 s` após o CTA.
- **Saída:** `public/audio/narration.wav` (`pcm_s16le`, `48000 Hz`, stereo) + `src/timings.json`.
- **Camada fonética obrigatória (`TTS_PHONETICS` + `PHONETIC_ALIASES`):** Mantenha o texto de tela limpo (`Artemis`, `GitHub`, `Claude`) e envie pronúncia corrigida apenas para o TTS (`Ártemis`, `Guit-râb`). Ao alterar `tts_text` ou `RATE`, apague `public/audio/boundaries.json` e os MP3s antigos antes de regenerar. Ouça amostras (`s01`–`s02` e termos técnicos/CTA) antes do render completo.
- **Nota de execução:** Se o WebSocket do `edge-tts` for bloqueado pelo sandbox, rode apenas o script Python com permissão de rede.

### 8.3 Chunking de Legendas (`src/timings.json`)
- Caixa alta, **3–5 palavras** ou **≤ 28 caracteres** por chunk.
- Quebrar sempre em pontuação forte (`.`, `?`, `!`, `:`).
- Preservar pares compostos (`10 MIL`, `POR CENTO`, `CLAUDE CODE`, `'LINK'`, `OPEN-SOURCE`).
- Rebalancear chunks de 1 palavra e evitar terminar bloco com artigo/preposição órfã (`A`, `E`, `O`, `DE`, `DA`, `DO`, `EM`, `NO`, `NA`, `QUE`, `COM`, `PARA`, `UM`, `UMA`).
- Cenas no `timings.json` devem ser contínuas (zero gaps/overlaps) e somar exatamente `totalFrames`.

### 8.4 Trilha Dark-Tech Lo-Fi Própria (`./templates/tools/generate_music.py`)
- Duração: `totalDurationSec + 1.0 s` (lida direto de `src/timings.json`).
- Specs: `104 BPM`, progressão `Am9 – Fmaj7 – Dm9 – E7sus4`, pad quente low-pass + sub-bass suave + kick lo-fi abafado + shaker leve + arpejo sutil. Sem Content ID.
- Envelopes: `0.5 s` fade-in, `1.5 s` fade-out, pico normalizado em `-6.0 dBFS`.
- Mix no Remotion: `<Audio src={staticFile("audio/bg_tech.wav")} volume={0.14} />` (~`-18 a -22 dB` abaixo da voz em `volume={1.0}`).

### 8.5 Mapa dos 16 SFX Inclusos (`./assets/sfx/`)
Copie de `./assets/sfx/` para `public/sfx/` do novo projeto. Volume padrão **`0.20–0.28`** (`15–19 dB` abaixo da voz; um efeito por ação, disparados em `<Sequence>` relativos a `scene.startFrame + Math.round(scene.durationFrames * cue.rel)`):

| Arquivo | Uso recomendado |
| --- | --- |
| `entra.wav` (`0.24`) | Abertura da primeira cena |
| `whoosh.wav` / `whoosh2.wav` / `whoosh3.wav` (`0.20–0.23`) | Cortes de cena e transições |
| `click.wav` (`0.22–0.25`) | Toques de IA, cliques em botão e UI |
| `pop.wav` / `pop2.wav` (`0.20–0.24`) | Entrada de cards, badges e comentário enviado |
| `ok.wav` (`0.22`) | Confirmação de etapa / check |
| `obturador.wav` (`0.27`) | Captura de prints / screenshots |
| `enchufe.wav` (`0.26`) | Conexão de hub / MCP / integração |
| `logro.wav` (`0.28`) | Pico de métrica / benchmark (`+99%`) |
| `cristal.wav` (`0.27`) | Popup de link / DM no CTA |
| `papel.wav` (`0.20–0.24`) | Recorte/cartão de papel pousando (Modo B) |
| `pagina.wav` (`0.20–0.24`) | Virada de folha/documento/aba (Modo B) |
| `golpe.wav` (`0.25–0.28`) | Carimbo na batida / impacto de consequência (Modo B) |
| `tick.wav` (`0.18–0.22`) | Relógio, odômetro, contador ou marcação de régua |

### 8.6 Masterização e Verificação Final (FFmpeg sem reencodar vídeo)
```powershell
# Modo A (Dark-Tech com voz): -16 LUFS
ffmpeg -y -i out/_raw.mp4 -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k out/<nome>_1080x1920.mp4

# Modo B/C com voz: -14 LUFS, pico <= -1.2 dBTP
ffmpeg -y -i out/_raw.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.2:LRA=11" -ar 48000 -c:a aac -b:a 192k out/<nome>_1080x1920.mp4

# Modo B sem voz (colagem silenciosa): -20 LUFS
ffmpeg -y -i out/_raw.mp4 -c:v copy -af "loudnorm=I=-20:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k out/<nome>_1080x1920.mp4

# Conferir streams, duração e volume real
ffprobe -v quiet -print_format json -show_format -show_streams out/<nome>_1080x1920.mp4
ffmpeg -i out/<nome>_1080x1920.mp4 -af volumedetect -f null NUL
```
Alvo saudável:
- Modo A: `mean_volume` entre `-16.0` e `-19.5 dB`, `max_volume <= -1.0 dB`.
- Modo B/C com voz: `mean_volume` ~`-14 a -17 dB`, `max_volume <= -1.2 dB`.
- Modo B sem voz: `mean_volume` ~`-20 a -23 dB`.

---

## 9. Fluxo de Produção Passo a Passo (5 Etapas)

1. **Brief e Roteiro:** Faça no máximo 3–4 perguntas de múltipla escolha. Escreva o roteiro (4 batidas virais ou 10 cenas `s01`–`s10`), confira fontes em `CREDITOS.md`/`FONTES.md` e aprove o texto.
2. **Áudio e `timings.json`:** Copie `generate_voice.py` e `generate_music.py` de `./templates/tools/` para `tools/` do projeto, configure `SCENES` e `TTS_PHONETICS`, gere `narration.wav`, `bg_tech.wav` e `src/timings.json`, e valide pronúncias.
3. **Projeto + 1 Quadro-Chave + Cenas:**
   - Crie `src/{components,scenes}/`, `public/{fonts,audio,sfx}/`, `tools/`, `out/` e `qa/`.
   - Copie `./assets/fonts/*` → `public/fonts/`, `./assets/sfx/*` → `public/sfx/` e `./templates/*` → `src/`.
   - Personalize `topLabel`, `KEYWORD_COLORS` e `SCENE_ACCENTS` (Modo A) ou paleta creme/carvão + acento único (Modo B).
   - **Renderize 1 quadro-chave no estilo final e valide com o usuário** antes de montar/renderizar tudo.
4. **QA Visual Obrigatório (antes do render final):**
   - Rode `tsc --noEmit` (código `0`).
   - Renderize ~12 stills representativos cobrindo todas as cenas (`npx remotion still src/index.ts <CompId> qa/frame_XX.png --frame=<N> --gl=angle`).
   - Monte contact sheet 4×3 (`qa/contact_sheet.jpg`) e valide o checklist abaixo. **Corrija qualquer erro antes do render completo.**
5. **Render Final e Entrega:**
   - Renderize: `npx remotion render src/index.ts <CompId> out/_raw.mp4 --gl=angle --codec=h264 --crf=18`
   - Normalize áudio (`loudnorm`) conforme o modo (seção 8.6), apague `out/_raw.mp4`, valide com `ffprobe` + `volumedetect`, extraia `qa/final_storyboard.jpg` do MP4 final e entregue junto com `CREDITOS.md` e o aviso de escuta humana pendente.

### Checklist Unificado de QA Visual
- [ ] **Sincronismo de dados e fala:** Contadores/barras já atingiram o valor final antes de anunciar a resposta; eventos entram ~`-0,18 s` antes da palavra-âncora.
- [ ] **Zero colisão em gauges/chips:** Labels abaixo do SVG (nunca sobre o pivô); badges flutuantes fora do bezel do celular.
- [ ] **Sem ícones duplicados:** Nunca combinar ícone check + texto `✓` (usar `✓ SEGUINDO`, não `✓ SEGUINDO ✓`).
- [ ] **Cards finais equilibrados:** Conferir frame tardio do CTA para confirmar alinhamento central e preenchimento da linha.
- [ ] **Hierarquia e profundidade (Modo B):** 1 sujeito nítido por plano, 3 camadas visíveis (fundo baixo contraste + sujeito + primeiro plano desfocado sangrando na borda), 1 único acento saturado protagonista, hold `≥ 1,2 s`.
- [ ] **Zonas seguras e legendas:** Nada crítico fora de `x: 80–960, y: 260–1420` (ou `x: 56–1024, y: 180–1460` + legendas `y: 1540–1700` no Modo A), acentuação PT-BR perfeita, texto sobre suporte físico no Modo B.
- [ ] **Zero marca d'água de terceiros**, rosto real nunca gerado por IA e boa legibilidade em miniatura (`360×640`).
- [ ] **Áudio e entrega:** `ffprobe` + `volumedetect` dentro da meta, `CREDITOS.md` preenchido e escuta humana declarada como pendente.

---

## 10. Portabilidade e Backup no GitHub (`dpaty/estilo-skill`)

Esta skill está guardada no repositório privado **`https://github.com/dpaty/estilo-skill`** para manter o PC leve e sincronizado entre máquinas.

**Instalar ou restaurar em qualquer PC (Windows PowerShell):**
```powershell
# Instalação global (funciona em qualquer pasta)
git clone https://github.com/dpaty/estilo-skill.git "$env:USERPROFILE\.gemini\config\skills\estilo"

# Atualizar depois de novas melhorias
git -C "$env:USERPROFILE\.gemini\config\skills\estilo" pull
```

**Publicar melhorias feitas na skill:**
Ao finalizar uma melhoria validada no `SKILL.md` ou nos templates, sincronize com uma cópia do repo `dpaty/estilo-skill` e faça `git add . && git commit -m "update: ..." && git push`. Projetos antigos pesados (`node_modules/`, `out/`, `.venv/`, renders) **nunca** devem ser versionados no repositório da skill.
