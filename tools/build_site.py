#!/usr/bin/env python3
"""Build the static bilingual LingoFuse Apps showcase site.

No external dependencies. Writes docs/index.html (Chinese) and
docs/en/index.html (English), plus docs/assets/site.css and site.js.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

REPO = "https://github.com/PassByYou888/LingoFuse-Apps"
ISSUE_NEW = REPO + "/issues/new?template=submit-app.yml"
LINGOFUSE = "https://github.com/PassByYou888/LingoFuse"
TOOLS = "https://github.com/PassByYou888/LingoFuse-Tools"
AGENTHUB = "https://github.com/PassByYou888/Z-AgentHub"
SITE = "https://passbyyou888.github.io/LingoFuse-Apps/"

CATS = {
    "agents": {"zh": "智能体与工具链", "en": "Agents & Tooling", "color": "#FBBF24"},
    "tts": {"zh": "语音合成", "en": "Text-to-Speech", "color": "#A78BFA"},
    "asr": {"zh": "语音识别", "en": "Speech Recognition", "color": "#2DD4BF"},
    "vision": {"zh": "视觉与图像描述", "en": "Vision & Captioning", "color": "#38BDF8"},
    "decision": {"zh": "决策与翻译", "en": "Decision & Translation", "color": "#FB7185"},
    "community": {"zh": "社区作品", "en": "Community", "color": "#F472B6"},
}

APPS = [
    dict(
        id="z-agenthub",
        cat="agents",
        title_zh="Z-AgentHub 智能体应用中枢",
        title_en="Z-AgentHub Agent Server",
        desc_zh="原生 LingoFuse 服务端 + 桌面控制台：MCP、会话、任务编排、多模态输入与 16 种语言官方客户端统一接入。",
        desc_en="Native LingoFuse server and desktop console with MCP, sessions, orchestration, multimodal input and 16 official language clients.",
        tags=["Agent runtime", "MCP", "desktop GUI", "Python + Pascal"],
        cover="assets/shots/z-agenthub.png",
        url=AGENTHUB,
        badge_zh="110/110 测试",
        badge_en="110/110 tests",
    ),
    dict(
        id="lingofuse-tools",
        cat="agents",
        title_zh="LingoFuse-Tools 接口生成层",
        title_en="LingoFuse-Tools Interface Generator",
        desc_zh="一份 Pascal 单元或 C 头文件，生成 26 ABI、29 JSON ABI、26 MCP 目标，以及配套测试、构建脚本和文档。",
        desc_en="One Pascal unit or C header generates 26 ABI, 29 JSON ABI and 26 MCP targets with tests, build scripts and documentation.",
        tags=["Codegen", "26 ABI", "29 JSON ABI", "26 MCP"],
        cover="assets/covers/lingofuse-tools.svg",
        url=TOOLS,
        badge_zh="一份声明 · 零漂移",
        badge_en="One source · zero drift",
    ),
    dict(
        id="agent-clients",
        cat="agents",
        title_zh="官方多语言 Agent 客户端矩阵",
        title_en="Official Agent Client Matrix",
        desc_zh="17 个官方客户端仓库、16 种语言，共享 Z-AgentHub 的会话状态、工具注册表与同一套 JSON 契约。",
        desc_en="17 official client repositories across 16 languages, sharing Z-AgentHub session state, tool registry and one JSON contract.",
        tags=["Pascal", "Python", "C++", "16 languages"],
        cover="assets/covers/agent-clients.svg",
        url=AGENTHUB + "#official-clients",
        badge_zh="17 仓库 · 16 语言",
        badge_en="17 repos · 16 languages",
    ),
    dict(
        id="tts-lf",
        cat="tts",
        title_zh="TTS-LF 多引擎语音合成节点",
        title_en="TTS-LF Multi-Engine Speech Node",
        desc_zh="挂在 ipc:tts 的统一语音合成服务：统一的 text / engine / voice / speed 接口，8 个引擎已验证，输出 WAV，自带 Pascal 客户端与 LCL 演示。",
        desc_en="Unified text-to-speech node on ipc:tts: one text / engine / voice / speed API, eight verified engines, WAV output, Pascal client and LCL demos.",
        tags=["ipc:tts", "8 engines", "WAV", "Lazarus LCL"],
        cover="assets/shots/tts-lf.jpg",
        url="https://github.com/PassByYou888/TTS-LF",
        badge_zh="8 引擎已启用",
        badge_en="8 engines enabled",
    ),
    dict(
        id="ztts-kokoro",
        cat="tts",
        title_zh="zTTS-Kokoro 独立单后端",
        title_en="zTTS-Kokoro Standalone Backend",
        desc_zh="Kokoro-82M v1.1 多语言 ONNX：103 个说话人、24 kHz，CPU 即可推理，通过 ipc:tts 对外服务。",
        desc_en="Kokoro-82M v1.1 multilingual ONNX: 103 voices at 24 kHz, CPU inference, exposed through ipc:tts.",
        tags=["Kokoro-82M", "103 voices", "CPU", "ONNX"],
        cover="assets/covers/ztts-kokoro.svg",
        url="https://github.com/PassByYou888/zTTS-Kokoro",
        badge_zh="10/10 自检",
        badge_en="10/10 self-test",
    ),
    dict(
        id="ztts-melotts",
        cat="tts",
        title_zh="zTTS-MeloTTS 中文合成",
        title_en="zTTS-MeloTTS Chinese Backend",
        desc_zh="独立 MeloTTS 中文后端：CPU / CUDA 双路径，带响应式 WebUI、批量文本合成与 Pascal 10 项自检。",
        desc_en="Standalone MeloTTS Chinese backend with CPU/CUDA paths, responsive WebUI, batch synthesis and a 10-check Pascal self-test.",
        tags=["MeloTTS", "Chinese", "WebUI", "Batch"],
        cover="assets/shots/ztts-melotts.jpg",
        url="https://github.com/PassByYou888/zTTS-MeloTTS",
        badge_zh="CPU + CUDA",
        badge_en="CPU + CUDA",
    ),
    dict(
        id="ztts-cosyvoice2",
        cat="tts",
        title_zh="zTTS-CosyVoice2 零样本克隆",
        title_en="zTTS-CosyVoice2 Zero-Shot Voice",
        desc_zh="独立 CosyVoice2-0.5B 后端：内置参考音色可直接文本合成，也支持参考音频 + 文本的零样本克隆，带 Linux 脚本。",
        desc_en="Standalone CosyVoice2-0.5B backend with a built-in reference voice for text-only synthesis or reference-audio zero-shot cloning, plus Linux scripts.",
        tags=["CosyVoice2", "Zero-shot", "24 kHz", "Linux scripts"],
        cover="assets/shots/ztts-cosyvoice2.jpg",
        url="https://github.com/PassByYou888/zTTS-CosyVoice2",
        badge_zh="24 kHz WAV",
        badge_en="24 kHz WAV",
    ),
    dict(
        id="zasr-sensevoice",
        cat="asr",
        title_zh="zASR-SenseVoice 多语种识别",
        title_en="zASR-SenseVoice Multilingual ASR",
        desc_zh="独立 SenseVoiceSmall 服务：自动语种检测、逆文本正则化、情绪与音频事件标签，带 WebUI、批量转写与 Pascal 客户端。",
        desc_en="Standalone SenseVoiceSmall service with language detection, ITN, emotion and audio-event tags, WebUI, batch transcription and Pascal client.",
        tags=["SenseVoiceSmall", "ipc:asr", "Emotion tags", "CPU/CUDA"],
        cover="assets/shots/zasr-sensevoice.jpg",
        url="https://github.com/PassByYou888/zASR-SenseVoice",
        badge_zh="10/10 自检",
        badge_en="10/10 self-test",
    ),
    dict(
        id="zasr-whispercpp",
        cat="asr",
        title_zh="zASR-WhisperCPP 离线转写",
        title_en="zASR-WhisperCPP Offline ASR",
        desc_zh="Whisper large-v3-turbo GGML 通过 whisper.cpp 离线执行：CPU f16、内置音频解码，返回置信度与段时间戳。",
        desc_en="Whisper large-v3-turbo GGML running offline through whisper.cpp: CPU f16, built-in audio decoding, confidence and segment timestamps.",
        tags=["whisper.cpp", "100+ languages", "CPU f16", "Timestamps"],
        cover="assets/shots/zasr-whispercpp.jpg",
        url="https://github.com/PassByYou888/zASR-WhisperCPP",
        badge_zh="101 语言选项",
        badge_en="101 language values",
    ),
    dict(
        id="zasr-qwen3",
        cat="asr",
        title_zh="zASR-Qwen3-ASR 1.7B",
        title_en="zASR-Qwen3-ASR 1.7B",
        desc_zh="Qwen3-ASR 1.7B 离线服务：30+ 语言、自动语种检测与上下文提示，CPU / CUDA 双路径验证，统一 ipc:asr 契约。",
        desc_en="Offline Qwen3-ASR 1.7B service: 30+ languages, automatic detection and context hints, verified on CPU and CUDA under the same ipc:asr contract.",
        tags=["Qwen3-ASR", "30+ languages", "Context prompt", "PyTorch"],
        cover="assets/shots/zasr-qwen3.jpg",
        url="https://github.com/PassByYou888/zASR-Qwen3-ASR",
        badge_zh="30+ 语言",
        badge_en="30+ languages",
    ),
    dict(
        id="zasr-firered",
        cat="asr",
        title_zh="zASR-FireRedASR2",
        title_en="zASR-FireRedASR2",
        desc_zh="FireRedASR2-AED 单后端：普通话、20+ 方言口音、英语与中英混说，带批量转写与 CPU / CUDA 自检。",
        desc_en="FireRedASR2-AED single backend for Mandarin, 20+ dialects and accents, English and code-switching, with batch demo and CPU/CUDA self-tests.",
        tags=["FireRedASR2", "Dialects", "Code-switching", "Batch"],
        cover="assets/shots/zasr-firered.jpg",
        url="https://github.com/PassByYou888/zASR-FireRedASR2",
        badge_zh="20+ 方言口音",
        badge_en="20+ dialects",
    ),
    dict(
        id="sam3",
        cat="vision",
        title_zh="SAM3.Pascal 概念分割",
        title_en="SAM3.Pascal Concept Segmentation",
        desc_zh="纯 Pascal 客户端栈 + C++ ggml/GGUF 推理引擎：文本 / 点 / 框提示分割，6 个 Z.Sam3 单元、61 个 Delphi & Lazarus 演示。",
        desc_en="Pure Pascal client stack with a C++ ggml/GGUF engine: text, point and box prompts, six Z.Sam3 units and 61 Delphi & Lazarus demos.",
        tags=["SAM3", "6 client units", "61 demos", "ipc sam3_api"],
        cover="assets/covers/sam3.svg",
        url="https://github.com/PassByYou888/SAM3.Pascal",
        badge_zh="59 张实拍截图",
        badge_en="59 real screenshots",
    ),
    dict(
        id="zcaption",
        cat="vision",
        title_zh="zCaption-LF 本地图生文",
        title_en="zCaption-LF Local Image Captioning",
        desc_zh="ipc:caption 图生文服务：Florence-2、BLIP、OFA-CN、mPLUG 七个模型，中英文一句话描述，CLI / Studio / Compare 三个演示。",
        desc_en="Image-to-caption service on ipc:caption: seven models across Florence-2, BLIP, OFA-CN and mPLUG, Chinese and English captions, three verified demos.",
        tags=["Florence-2", "BLIP", "OFA-CN", "mPLUG"],
        cover="assets/shots/zcaption.jpg",
        url="https://github.com/PassByYou888/zCaption-LF",
        badge_zh="7 模型 · 18/18 冒烟",
        badge_en="7 models · 18/18 smoke",
    ),
    dict(
        id="laya",
        cat="decision",
        title_zh="LayaForPascal 决策引擎",
        title_en="LayaForPascal Decision Engine",
        desc_zh="Laya 决策引擎的纯 Pascal 客户端栈：8 个核心单元、LingoFuse IPC / HTTP 桥接，覆盖统计、运筹、排程与政务的 250 个演示。",
        desc_en="Pure Pascal client stack for the Laya decision engine: eight core units, LingoFuse IPC/HTTP bridges and 250 Delphi/Lazarus demos across statistics, OR, scheduling and public services.",
        tags=["Decision engine", "8 units", "250 demos", "IPC + HTTP"],
        cover="assets/shots/laya.png",
        url="https://github.com/PassByYou888/LayaForPascal",
        badge_zh="250 个演示",
        badge_en="250 demos",
    ),
    dict(
        id="ctranslate2",
        cat="decision",
        title_zh="CTranslate2-LF 本地翻译",
        title_en="CTranslate2-LF Local Translation",
        desc_zh="CTranslate2 4.9.4 + OPUS-MT 英中 / 中英翻译节点 ipc:ct2：CPU / CUDA 后端可选，C++ 服务端与 Pascal / Lazarus 客户端。",
        desc_en="CTranslate2 4.9.4 + OPUS-MT English–Chinese translation node on ipc:ct2: selectable CPU/CUDA backends, C++ server and Pascal/Lazarus client.",
        tags=["CTranslate2", "OPUS-MT", "CPU/CUDA", "ipc:ct2"],
        cover="assets/shots/ctranslate2.jpg",
        url="https://github.com/PassByYou888/CTranslate2-LF",
        badge_zh="8/8 自检通过",
        badge_en="8/8 self-check pass",
    ),
    dict(
        id="community",
        cat="community",
        title_zh="你的项目在这里",
        title_en="Your Project Here",
        desc_zh="用 LingoFuse 做的应用、绑定、工具、Demo 或实验都可以上墙；不要求成熟产品，提交仓库链接与一句话说明即可，没有图我们会画。",
        desc_en="An app, binding, tool, demo or experiment built on LingoFuse. A public repo and one-line description are enough; no screenshot? We will draw one.",
        tags=["Open call", "Issue template", "Community"],
        cover="assets/covers/community.svg",
        url=ISSUE_NEW,
        badge_zh="开放投稿",
        badge_en="Open call",
        cta=True,
    ),
]

EXTRAS = {
    "asr": [
        ("zASR-Whisper", "https://github.com/PassByYou888/zASR-Whisper"),
        ("zASR-sherpa-onnx", "https://github.com/PassByYou888/zASR-sherpa-onnx"),
        ("zASR-vosk-api", "https://github.com/PassByYou888/zASR-vosk-api"),
    ]
}

COPY = {
    "zh": {
        "lang": "zh-CN",
        "nav": ["应用集锦", "架构", "快速开始", "投稿"],
        "nav_ids": ["gallery", "architecture", "quickstart", "submit"],
        "switch": ("EN", "en/index.html"),
        "hero_kicker": "LINGOFUSE 生态 · 精选应用集锦",
        "hero_title": "一个运行时，<br><span class=\"grad\">长出真实应用。</span>",
        "hero_desc": "这里收录已经在跑、能编译、有演示的 LingoFuse 应用：从智能体中枢到语音、视觉、决策引擎和翻译节点。它们用不同语言书写，却通过同一个 IPC 运行时彼此通话。",
        "hero_cta1": "浏览应用 ↓",
        "hero_cta2": "提交你的作品 ↗",
        "hero_cta3": "GitHub 仓库",
        "stats": [("15", "个精选项目"), ("6", "大分类"), ("16", "种语言"), ("1", "个运行时")],
        "hero_visual_caption": "同一个内核，不同形态的应用",
        "gallery_kicker": "EXPLORE THE GALLERY",
        "gallery_title": "按分类浏览应用",
        "gallery_desc": "点开卡片直达源码仓库。截图来自项目真实演示；缺图项目使用无水印矢量插画，保持同一套视觉语言。",
        "search_placeholder": "搜索应用、端点或技术关键词…",
        "filter_all": "全部",
        "result_unit": "个项目",
        "show_text": "显示",
        "empty": "没有匹配的项目，换个关键词试试。",
        "open_repo": "查看仓库",
        "open_submit": "打开投稿模板",
        "extras_label": "同系列还有：",
        "arch_kicker": "UNDER THE HOOD",
        "arch_title": "为什么这些应用能互相通话？",
        "arch_desc": "它们共用 LingoFuse 的三层：扁平 C ABI 门面、应用运行时和 C4 隧道传输。Pascal 写一次服务，Python、C++、C#、TypeScript、Go、Rust…… 用同一套 JSON 信封调用。",
        "arch_cards": [
            ("01 · C ABI 门面", "Z.LingoFuse_Export.pas", "所有跨语言接口只传 Pointer / int64 / pansichar，不传记录体、不传对象、不传托管字符串；cdecl 导出配合不透明句柄，让任何语言都能做 FFI。"),
            ("02 · 应用运行时", "Z.LingoFuse_Core.pas", "TLF_App 管理模式、参数内存工具与服务生命周期；每个业务能力注册成命名端点，调用方只需要知道端点名和 API 名。"),
            ("03 · C4 隧道传输", "Z.Net.C4.LingoFuse.pas", "TC40_LF_Service、TC40_LF_SendTunnel、TC40_LF_RecvTunnel 承担本机与跨进程通信；客户端通过 LF_Call 发二进制请求，拿回 JSON 结果和 PNG / WAV 产物。"),
        ],
        "endpoints_label": "已落地的服务端点",
        "endpoints_note": "原生端点，无需把推理引擎塞进业务程序",
        "toolchain_label": "接口生成层 · LingoFuse-Tools",
        "toolchain_desc": "一份声明，零 IDL，零漂移",
        "toolchain_steps": [
            ("pascal_c_to_abi", "26 个 ABI 目标"),
            ("pascal_c_to_json_abi", "29 个 JSON ABI 目标"),
            ("pascal_c_to_mcp", "26 个 MCP 目标"),
        ],
        "quick_kicker": "QUICKSTART",
        "quick_title": "三步把能力接进任意语言",
        "quick_steps": [
            ("克隆地基", "拉下 LingoFuse 与 LingoFuse-Tools。前者是跨语言 IPC 运行时，后者负责从一份声明生成全部目标语言的调用代码、测试、构建脚本和文档。", "git clone https://github.com/PassByYou888/LingoFuse\ngit clone https://github.com/PassByYou888/LingoFuse-Tools"),
            ("生成接口", "按需要运行 pascal_c_to_abi、pascal_c_to_json_abi 或 pascal_c_to_mcp。改动声明后重新生成，所有目标一起刷新，不存在某个语言版本忘记同步。", "pascal_c_to_abi\npascal_c_to_json_abi\npascal_c_to_mcp"),
            ("注册端点，开始调用", "服务启动后挂在命名端点上；任意语言的客户端通过 LingoFuse 的 JSON 信封调用。调用方不必链接推理引擎 DLL，也不用关心后端是 Python、C++ 还是 Pascal。", "ipc:tts       统一语音合成\nipc:asr       统一语音识别\nipc:caption   图生文\nipc:ct2       英中 / 中英翻译"),
        ],
        "submit_kicker": "COMMUNITY · OPEN CALL",
        "submit_title": "你也在用 LingoFuse 做东西？",
        "submit_desc": "不需要是成熟产品。一个 CLI、一个插件、一个多语言绑定、一个奇怪的实验，都可以上墙。给出公开仓库链接、一句话说明和一张截图即可；没有截图，我们会为它画一张。",
        "submit_steps": [
            ("1", "把项目放到公开仓库", "只要它能编译、能运行、能说明用到了 LingoFuse 的哪一部分。"),
            ("2", "打开投稿模板", "填写项目名、仓库地址、分类、一句话说明和语言标签；有截图就附上。"),
            ("3", "进入集锦", "维护者核对后加一张卡片，并链接回你的仓库。初始收录 15 个自有项目，社区作品区从第一条真实投稿开始生长。"),
        ],
        "submit_cta": "打开投稿 Issue 模板 ↗",
        "submit_note": "本页不虚构用户案例；社区作品均以真实仓库与公开链接为准。",
        "footer_tag": "LingoFuse Apps · 由 Z 系开源生态维护 · MIT",
        "footer_links": ["LingoFuse 运行时", "LingoFuse-Tools", "Z-AgentHub", "zpascal.net", "GitHub @PassByYou888"],
        "footer_note": "项目名称与截图归各自源码仓库所有；矢量插画为本集锦原创，不含水印。",
        "nav_home": "首页",
    },
    "en": {
        "lang": "en",
        "nav": ["Gallery", "Architecture", "Quickstart", "Submit"],
        "nav_ids": ["gallery", "architecture", "quickstart", "submit"],
        "switch": ("中文", "../index.html"),
        "hero_kicker": "LINGOFUSE ECOSYSTEM · CURATED SHOWCASE",
        "hero_title": "One runtime.<br><span class=\"grad\">Many real applications.</span>",
        "hero_desc": "A gallery of LingoFuse applications that compile, run and ship with real demos — from an agent hub to speech, vision, decision engines and translation nodes. Written in many languages, they talk through one IPC runtime.",
        "hero_cta1": "Explore apps ↓",
        "hero_cta2": "Submit your build ↗",
        "hero_cta3": "GitHub repo",
        "stats": [("15", "curated builds"), ("6", "categories"), ("16", "languages"), ("1", "runtime")],
        "hero_visual_caption": "One core, many shapes of application",
        "gallery_kicker": "EXPLORE THE GALLERY",
        "gallery_title": "Browse by category",
        "gallery_desc": "Open any card to jump straight to the source repository. Screenshots come from real project demos; projects without screenshots use original watermark-free vector artwork.",
        "search_placeholder": "Search apps, endpoints or technical keywords…",
        "filter_all": "All",
        "result_unit": "projects",
        "show_text": "Showing",
        "empty": "No projects matched. Try another keyword.",
        "open_repo": "View repository",
        "open_submit": "Open submission template",
        "extras_label": "Also in this series:",
        "arch_kicker": "UNDER THE HOOD",
        "arch_title": "How do these apps talk to each other?",
        "arch_desc": "They share three layers of LingoFuse: a flat C ABI facade, the application runtime and the C4 tunnel transport. Write a service once in Pascal, then call it from Python, C++, C#, TypeScript, Go, Rust and more with one JSON envelope.",
        "arch_cards": [
            ("01 · C ABI facade", "Z.LingoFuse_Export.pas", "Every cross-language interface passes only Pointer / int64 / pansichar — no records, no objects, no managed strings. cdecl exports plus opaque handles make FFI possible from any language."),
            ("02 · Application runtime", "Z.LingoFuse_Core.pas", "TLF_App manages modes, argument-memory helpers and service lifecycle. Each capability is registered as a named endpoint; callers only need the endpoint and API names."),
            ("03 · C4 tunnel transport", "Z.Net.C4.LingoFuse.pas", "TC40_LF_Service, TC40_LF_SendTunnel and TC40_LF_RecvTunnel handle local and cross-process communication. Clients call LF_Call with a binary request and receive JSON results plus PNG / WAV artifacts."),
        ],
        "endpoints_label": "Shipped service endpoints",
        "endpoints_note": "Native endpoints — no inference engine linked into your app",
        "toolchain_label": "Interface generation · LingoFuse-Tools",
        "toolchain_desc": "One declaration, zero IDL, zero drift",
        "toolchain_steps": [
            ("pascal_c_to_abi", "26 ABI targets"),
            ("pascal_c_to_json_abi", "29 JSON ABI targets"),
            ("pascal_c_to_mcp", "26 MCP targets"),
        ],
        "quick_kicker": "QUICKSTART",
        "quick_title": "Three steps to any language",
        "quick_steps": [
            ("Clone the foundation", "Fetch LingoFuse and LingoFuse-Tools. The first is the cross-language IPC runtime; the second generates call code, tests, build scripts and docs for every target language from one declaration.", "git clone https://github.com/PassByYou888/LingoFuse\ngit clone https://github.com/PassByYou888/LingoFuse-Tools"),
            ("Generate interfaces", "Run pascal_c_to_abi, pascal_c_to_json_abi or pascal_c_to_mcp as needed. Change the declaration, regenerate, and every target refreshes together — no language variant silently drifts.", "pascal_c_to_abi\npascal_c_to_json_abi\npascal_c_to_mcp"),
            ("Register an endpoint and call it", "Services start behind named endpoints; clients in any language call them through LingoFuse's JSON envelope. Callers never link an inference DLL and never care whether the backend is Python, C++ or Pascal.", "ipc:tts       unified speech synthesis\nipc:asr       unified speech recognition\nipc:caption   image captioning\nipc:ct2       English / Chinese translation"),
        ],
        "submit_kicker": "COMMUNITY · OPEN CALL",
        "submit_title": "Building something with LingoFuse?",
        "submit_desc": "It does not have to be a polished product. A CLI, a plugin, a language binding, a strange experiment — all are welcome. Share a public repo, a one-line description and a screenshot; if you have no screenshot, we will draw one for you.",
        "submit_steps": [
            ("1", "Publish the project", "It only needs to compile, run, and explain which part of LingoFuse it uses."),
            ("2", "Open the submission template", "Fill in project name, repo URL, category, one-line description and language tags; attach a screenshot if available."),
            ("3", "Get featured", "A maintainer verifies it, adds a card and links back to your repository. The gallery starts with 15 first-party projects; the community section grows from real submissions."),
        ],
        "submit_cta": "Open submission issue template ↗",
        "submit_note": "No invented community cases. Every community entry must have a real repository and public link.",
        "footer_tag": "LingoFuse Apps · maintained by the Z open-source ecosystem · MIT",
        "footer_links": ["LingoFuse runtime", "LingoFuse-Tools", "Z-AgentHub", "zpascal.net", "GitHub @PassByYou888"],
        "footer_note": "Project names and screenshots belong to their respective repositories. Vector illustrations are original to this gallery and carry no watermark.",
        "nav_home": "Home",
    },
}

FOOTER_URLS = [LINGOFUSE, TOOLS, AGENTHUB, "https://zpascal.net/", "https://github.com/PassByYou888"]

CSS = r"""
:root{
  --bg:#070d18;--bg2:#0a1322;--panel:#0e1a2c;--panel2:#111f34;--line:rgba(125,211,252,.14);
  --text:#e8f1fb;--muted:#9ab2ca;--dim:#6f8aa6;--cyan:#67e8f9;--teal:#5eead4;--amber:#fbbf24;--coral:#fb7185;--violet:#a78bfa;
  --max:1240px;--radius:22px;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;color:var(--text);background:
  radial-gradient(1200px 700px at 85% -5%,rgba(34,211,238,.12),transparent 60%),
  radial-gradient(900px 600px at 5% 30%,rgba(129,140,248,.08),transparent 55%),
  linear-gradient(180deg,#07101d 0%,#070d18 55%,#080f1c 100%);
  font-family:"Segoe UI","Microsoft YaHei",system-ui,-apple-system,BlinkMacSystemFont,sans-serif;
  font-size:16px;line-height:1.65;-webkit-font-smoothing:antialiased;}
a{color:inherit;text-decoration:none}
img{max-width:100%;display:block}
.wrap{max-width:var(--max);margin:0 auto;padding:0 24px}
.mono{font-family:"Cascadia Code",Consolas,"SFMono-Regular",Menlo,monospace}

/* header */
header.site{position:sticky;top:0;z-index:50;backdrop-filter:blur(16px);background:rgba(7,13,24,.78);border-bottom:1px solid rgba(125,211,252,.12)}
.nav{display:flex;align-items:center;gap:24px;height:66px}
.brand{display:flex;align-items:center;gap:11px;font-weight:800;letter-spacing:.2px;font-size:19px;white-space:nowrap}
.brand-mark{width:30px;height:30px;border-radius:9px;background:linear-gradient(135deg,#22d3ee,#818cf8);display:grid;place-items:center;color:#04111f;font-size:15px;font-weight:900;box-shadow:0 0 24px rgba(34,211,238,.35)}
.nav-links{display:flex;gap:22px;margin-left:8px;color:#b9cee2;font-size:15px}
.nav-links a:hover{color:#fff}
.nav-right{margin-left:auto;display:flex;align-items:center;gap:10px}
.pill-link{border:1px solid rgba(125,211,252,.22);padding:7px 13px;border-radius:999px;font-size:14px;color:#cfe8fb;white-space:nowrap}
.pill-link:hover{border-color:rgba(125,211,252,.55);background:rgba(34,211,238,.07)}
.lang{font-size:14px;color:#8faac3}
.lang:hover{color:#fff}

/* hero */
.hero{padding:70px 0 44px}
.hero-grid{display:grid;grid-template-columns:1.08fr .92fr;gap:40px;align-items:center}
.kicker{display:inline-flex;align-items:center;gap:8px;font-size:12.5px;font-weight:800;letter-spacing:1.6px;color:#7dd3fc;border:1px solid rgba(34,211,238,.36);background:rgba(13,38,56,.55);padding:7px 14px;border-radius:999px;text-transform:uppercase}
h1{font-size:clamp(44px,6.1vw,76px);line-height:1.04;letter-spacing:-2.4px;margin:22px 0 20px;font-weight:900}
h1 .grad{background:linear-gradient(92deg,#7dd3fc 0%,#5eead4 55%,#a7f3d0 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.hero-desc{font-size:18px;color:#b4c9dd;max-width:660px;margin:0 0 28px;line-height:1.75}
.cta-row{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:12px 20px;border-radius:14px;font-weight:800;font-size:15px;border:1px solid transparent;transition:.18s ease}
.btn-primary{background:linear-gradient(100deg,#22d3ee,#38bdf8);color:#041522;box-shadow:0 10px 30px rgba(34,211,238,.22)}
.btn-primary:hover{transform:translateY(-2px);box-shadow:0 14px 34px rgba(34,211,238,.3)}
.btn-ghost{background:rgba(12,26,43,.7);border-color:rgba(125,211,252,.22);color:#d4e8fa}
.btn-ghost:hover{border-color:rgba(125,211,252,.55);background:rgba(17,37,58,.85)}
.btn-warm{background:linear-gradient(100deg,#fb7185,#fbbf24);color:#251205}
.btn-warm:hover{transform:translateY(-2px)}
.hero-visual{position:relative;min-height:420px;display:flex;align-items:center;justify-content:center}
.hero-visual svg{width:min(100%,560px);height:auto;filter:drop-shadow(0 24px 50px rgba(1,5,14,.5))}
.hero-caption{text-align:center;color:#6f8aa6;font-size:13.5px;margin-top:2px;letter-spacing:.4px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:38px}
.stat{border:1px solid var(--line);background:linear-gradient(180deg,rgba(16,29,48,.8),rgba(11,20,35,.65));border-radius:18px;padding:18px 20px}
.stat b{display:block;font-size:29px;line-height:1.1;font-weight:900;color:#f1f8ff}
.stat span{font-size:13.5px;color:var(--muted)}

/* sections */
section{padding:66px 0}
.section-head{max-width:760px;margin-bottom:34px}
h2{font-size:clamp(30px,4vw,46px);line-height:1.15;letter-spacing:-1.1px;margin:14px 0 12px;font-weight:900}
.section-desc{color:#a9bfd5;font-size:17px;line-height:1.75;margin:0}
.divider{height:1px;background:linear-gradient(90deg,transparent,rgba(125,211,252,.22),transparent);margin:0 auto;max-width:var(--max)}

/* gallery controls */
.controls{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;margin:26px 0 16px}
.filters{display:flex;flex-wrap:wrap;gap:8px}
.chip{appearance:none;border:1px solid rgba(125,211,252,.18);background:rgba(12,24,40,.68);color:#bcd2e8;padding:8px 14px;border-radius:999px;font-size:14px;font-weight:650;cursor:pointer;transition:.16s}
.chip:hover{border-color:rgba(125,211,252,.45);color:#fff}
.chip.active{background:linear-gradient(100deg,rgba(34,211,238,.2),rgba(94,234,212,.16));border-color:rgba(94,234,212,.58);color:#e9fffb}
.chip .cnt{opacity:.65;margin-left:5px;font-size:12.5px}
.search{flex:1 1 260px;max-width:360px;position:relative}
.search input{width:100%;height:40px;border-radius:999px;border:1px solid rgba(125,211,252,.18);background:rgba(10,20,35,.8);color:#e9f4ff;padding:0 16px 0 38px;font-size:14px;outline:none}
.search input:focus{border-color:rgba(94,234,212,.6);box-shadow:0 0 0 3px rgba(34,211,238,.1)}
.search svg{position:absolute;left:14px;top:12px;opacity:.55}
.result-line{display:flex;justify-content:space-between;align-items:center;color:#7f9bb6;font-size:13.5px;margin:6px 0 22px}

/* grid & cards */
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(330px,1fr));gap:24px}
.card{position:relative;display:flex;flex-direction:column;background:linear-gradient(180deg,#101c30 0%,#0b1525 100%);border:1px solid rgba(125,211,252,.15);border-radius:var(--radius);overflow:hidden;transition:transform .2s ease,border-color .2s ease,box-shadow .2s ease;min-width:0}
.card:hover{transform:translateY(-5px);border-color:rgba(125,211,252,.45);box-shadow:0 22px 46px rgba(1,6,14,.55)}
.card.is-hidden{display:none}
.card.community{border-color:rgba(251,113,133,.28);background:linear-gradient(180deg,#1a1728 0%,#101321 100%)}
.card-media{position:relative;aspect-ratio:16/10;background:radial-gradient(600px 260px at 50% 20%,#0e2036,#07101f 75%);overflow:hidden;border-bottom:1px solid rgba(125,211,252,.1)}
.card-media img{width:100%;height:100%;object-fit:contain;object-position:center}
.card:hover .card-media img{transform:scale(1.015)}
.cat-dot{width:7px;height:7px;border-radius:50%;display:inline-block}
.badge-right{display:inline-flex;align-items:center;padding:4px 9px;border-radius:8px;background:rgba(6,13,24,.8);border:1px solid rgba(255,255,255,.12);color:#9fc3de;font-size:11.5px;font-family:"Cascadia Code",Consolas,monospace;white-space:nowrap}
.card-meta{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:2px}
.card-body{padding:16px 20px 20px;display:flex;flex-direction:column;flex:1;gap:10px}
.card-title{font-size:19.5px;font-weight:800;line-height:1.35;letter-spacing:-.2px;margin:0}
.card-desc{color:#a9bfd5;font-size:14.5px;line-height:1.68;margin:0;flex:1}
.tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:2px}
.tag{font-size:11.5px;color:#9eb9d2;border:1px solid rgba(125,211,252,.15);background:rgba(10,22,37,.65);border-radius:7px;padding:3px 7px;white-space:nowrap}
.card-link{display:flex;align-items:center;justify-content:space-between;margin-top:6px;padding-top:12px;border-top:1px solid rgba(125,211,252,.1);color:#8fe9fa;font-size:13.5px;font-weight:750}
.card-link .arrow{transition:transform .2s}
.card:hover .card-link .arrow{transform:translateX(4px)}
.extras{grid-column:1/-1;border:1px dashed rgba(125,211,252,.22);border-radius:16px;padding:14px 18px;color:#96b1ca;font-size:14px;background:rgba(9,19,33,.55)}
.extras a{color:#8fe9fa;margin-right:12px;text-decoration:underline;text-decoration-color:rgba(143,233,250,.35);text-underline-offset:3px}
.extras a:hover{color:#fff}
.empty{display:none;padding:36px;text-align:center;border:1px dashed rgba(125,211,252,.24);border-radius:18px;color:#94b0c9}
.empty.show{display:block}

/* architecture */
.arch-panel{border:1px solid rgba(125,211,252,.16);border-radius:26px;background:
  radial-gradient(800px 320px at 80% 0%,rgba(34,211,238,.08),transparent 60%),
  linear-gradient(180deg,rgba(14,27,46,.92),rgba(9,17,30,.92));padding:26px;box-shadow:0 24px 60px rgba(1,5,13,.35)}
.flow{display:grid;grid-template-columns:1fr 34px 1fr 34px 1fr;gap:10px;align-items:stretch;margin-bottom:24px}
.flow-box{border:1px solid rgba(125,211,252,.16);background:rgba(8,17,30,.76);border-radius:18px;padding:16px 16px 14px}
.flow-box h4{margin:0 0 10px;font-size:13px;letter-spacing:1.3px;color:#7dd3fc;text-transform:uppercase}
.flow-box p{margin:0;color:#9fb8cf;font-size:13.5px;line-height:1.65}
.flow-items{display:flex;flex-wrap:wrap;gap:7px;margin-top:2px}
.flow-items span{font-family:"Cascadia Code",Consolas,monospace;font-size:12.5px;color:#d7efff;border:1px solid rgba(125,211,252,.18);background:rgba(12,28,45,.8);padding:4px 8px;border-radius:8px}
.flow-arrow{display:grid;place-items:center;color:#4a7f9f;font-size:24px;font-weight:700}
.arch-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.arch-card{border:1px solid rgba(125,211,252,.12);background:rgba(8,17,30,.68);border-radius:18px;padding:18px}
.arch-card .num{font-size:12px;color:#68d8ee;letter-spacing:1.1px;font-weight:800}
.arch-card h3{font-size:18px;margin:6px 0 8px}
.arch-card p{color:#9eb8cf;font-size:14px;line-height:1.7;margin:0}
.arch-card code{font-family:"Cascadia Code",Consolas,monospace;font-size:12.5px;color:#a5f3fc;background:rgba(13,39,57,.65);padding:2px 5px;border-radius:5px}
.toolchain{margin-top:18px;display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;border-top:1px solid rgba(125,211,252,.1);padding-top:18px}
.toolchain-title{font-weight:800;color:#dff5ff}
.toolchain-title small{display:block;font-weight:500;color:#7f9bb6;font-size:12.5px;letter-spacing:.2px}
.toolchain-steps{display:flex;flex-wrap:wrap;gap:10px}
.toolchain-step{border:1px solid rgba(125,211,252,.18);background:rgba(9,22,38,.8);border-radius:12px;padding:8px 12px;font-size:12.5px;color:#bcd8ee}
.toolchain-step b{display:block;font-family:"Cascadia Code",Consolas,monospace;color:#7dd3fc;font-size:12.5px;font-weight:600}
.endpoint-note{display:flex;flex-wrap:wrap;align-items:center;gap:9px;margin-top:16px;color:#7f9bb6;font-size:13px}
.endpoint-note code{font-family:"Cascadia Code",Consolas,monospace;color:#99f6e4;border:1px solid rgba(45,212,191,.25);background:rgba(9,35,42,.55);padding:3px 8px;border-radius:7px;font-size:12.5px}

/* quickstart */
.steps-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.step{border:1px solid rgba(125,211,252,.15);border-radius:20px;background:linear-gradient(180deg,#0f1c30,#0a1424);padding:22px;display:flex;flex-direction:column;gap:10px}
.step-num{width:34px;height:34px;border-radius:11px;display:grid;place-items:center;background:linear-gradient(135deg,rgba(34,211,238,.22),rgba(129,140,248,.2));border:1px solid rgba(125,211,252,.3);color:#a5f3fc;font-weight:900}
.step h3{margin:2px 0 0;font-size:19px}
.step p{margin:0;color:#a5bdd4;font-size:14.5px;line-height:1.7;flex:1}
pre.code{margin:6px 0 0;padding:14px 15px;border-radius:12px;background:#060e1a;border:1px solid rgba(125,211,252,.14);color:#8ee7f7;font-family:"Cascadia Code",Consolas,monospace;font-size:12.5px;line-height:1.65;white-space:pre-wrap;overflow-wrap:anywhere}

/* submit */
.submit-panel{position:relative;overflow:hidden;border:1px solid rgba(251,113,133,.28);border-radius:28px;padding:34px;background:
  radial-gradient(700px 320px at 90% 10%,rgba(251,113,133,.14),transparent 65%),
  radial-gradient(600px 300px at 5% 90%,rgba(251,191,36,.09),transparent 60%),
  linear-gradient(140deg,#1c1528 0%,#101424 55%,#0c1422 100%);display:grid;grid-template-columns:1.05fr .95fr;gap:38px;align-items:center}
.submit-panel h2{margin-top:12px}
.submit-panel .section-desc{color:#c4b9cf}
.submit-steps{display:flex;flex-direction:column;gap:11px}
.submit-step{display:flex;gap:13px;align-items:flex-start;border:1px solid rgba(251,113,133,.17);background:rgba(10,17,30,.58);border-radius:16px;padding:13px 15px}
.submit-step .snum{flex:0 0 auto;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#fb7185,#fbbf24);color:#2b1208;font-weight:900;font-size:13px;margin-top:1px}
.submit-step b{display:block;font-size:15.5px;color:#fff4e8}
.submit-step span{display:block;color:#b6aec6;font-size:13.5px;line-height:1.65;margin-top:2px}
.submit-actions{display:flex;flex-wrap:wrap;align-items:center;gap:14px;margin-top:22px}
.submit-note{color:#8f8aa6;font-size:12.5px;margin-top:10px}

/* footer */
footer.site{border-top:1px solid rgba(125,211,252,.12);padding:34px 0 46px;color:#7f9ab5;font-size:14px;background:rgba(5,11,21,.55)}
.footer-top{display:flex;flex-wrap:wrap;gap:16px;justify-content:space-between;align-items:center;margin-bottom:18px}
.footer-brand{font-weight:800;color:#d8ecfb}
.footer-links{display:flex;flex-wrap:wrap;gap:16px}
.footer-links a:hover{color:#fff}
.footer-bottom{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between;color:#607a94;font-size:12.5px;border-top:1px solid rgba(125,211,252,.08);padding-top:16px}

@media(max-width:980px){
  .hero-grid,.submit-panel{grid-template-columns:1fr}
  .hero-visual{min-height:340px;order:-1}
  .hero-visual svg{width:min(100%,430px)}
  .arch-cards,.steps-grid{grid-template-columns:1fr}
  .flow{grid-template-columns:1fr;gap:8px}
  .flow-arrow{transform:rotate(90deg);height:22px}
}
@media(max-width:720px){
  .nav-links{display:none}
  .nav{gap:12px}
  .stats{grid-template-columns:repeat(2,1fr)}
  .hero{padding-top:44px}
  .hero-desc{font-size:16px}
  .controls{align-items:stretch}
  .search{max-width:none}
  .grid{grid-template-columns:1fr}
  section{padding:48px 0}
  .arch-panel,.submit-panel{padding:20px;border-radius:22px}
  .badge-right{display:none}
}
@media(prefers-reduced-motion:reduce){
  *{scroll-behavior:auto!important;transition:none!important}
}
"""

JS = r"""
(function () {
  var grid = document.getElementById('grid');
  if (!grid) return;
  var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
  var chips = Array.prototype.slice.call(document.querySelectorAll('.chip[data-filter]'));
  var search = document.getElementById('search');
  var empty = document.getElementById('empty');
  var countEl = document.getElementById('count');
  var lang = (document.documentElement.lang || 'zh').toLowerCase().indexOf('zh') === 0 ? 'zh' : 'en';
  var unit = lang === 'zh' ? '个项目' : 'projects';
  var active = 'all';
  function apply() {
    var q = (search && search.value || '').trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (card) {
      var catOk = active === 'all' || card.getAttribute('data-cat') === active;
      var text = (card.getAttribute('data-search') || '').toLowerCase();
      var qOk = !q || text.indexOf(q) !== -1;
      var ok = catOk && qOk;
      card.classList.toggle('is-hidden', !ok);
      if (ok) shown += 1;
    });
    if (empty) empty.classList.toggle('show', shown === 0);
    if (countEl) countEl.textContent = String(shown);
  }
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      active = chip.getAttribute('data-filter') || 'all';
      chips.forEach(function (c) { c.classList.toggle('active', c === chip); });
      apply();
    });
  });
  if (search) search.addEventListener('input', apply);
  apply();
})();
"""

HERO_SVG = r"""
<svg viewBox="0 0 620 620" role="img" aria-label="LingoFuse core connected to six application categories">
  <defs>
    <radialGradient id="hg1" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#22d3ee" stop-opacity=".34"/><stop offset="1" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="hg2" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#818cf8" stop-opacity=".30"/><stop offset="1" stop-color="#818cf8" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hcore" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#818cf8"/>
    </linearGradient>
    <filter id="hs" x="-30%" y="-30%" width="160%" height="170%">
      <feDropShadow dx="0" dy="14" stdDeviation="18" flood-color="#020611" flood-opacity=".65"/>
    </filter>
    <filter id="hglow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <circle cx="310" cy="310" r="290" fill="url(#hg1)"/>
  <circle cx="440" cy="140" r="190" fill="url(#hg2)"/>
  <circle cx="310" cy="310" r="236" fill="none" stroke="#38bdf8" stroke-opacity=".18" stroke-width="1.5"/>
  <circle cx="310" cy="310" r="174" fill="none" stroke="#22d3ee" stroke-opacity=".2" stroke-width="1.5" stroke-dasharray="6 11"/>
  <g stroke="#38bdf8" stroke-opacity=".42" stroke-width="2">
    <path d="M310 310 L310 105"/><path d="M310 310 L490 220"/><path d="M310 310 L490 448"/>
    <path d="M310 310 L310 520"/><path d="M310 310 L130 448"/><path d="M310 310 L130 220"/>
  </g>
  <g font-family="'Segoe UI','Microsoft YaHei',Arial,sans-serif" text-anchor="middle">
    <!-- nodes -->
    <g filter="url(#hs)">
      <rect x="220" y="30" width="180" height="62" rx="19" fill="#0d2236" stroke="#38bdf8" stroke-width="1.5"/>
      <text x="310" y="58" fill="#f8fafc" font-size="18" font-weight="800">Agents</text>
      <text x="310" y="79" fill="#7dd3fc" font-size="11.5">Z-AgentHub · MCP</text>

      <rect x="430" y="170" width="168" height="62" rx="19" fill="#1b1733" stroke="#a78bfa" stroke-width="1.5"/>
      <text x="514" y="198" fill="#f8fafc" font-size="18" font-weight="800">TTS</text>
      <text x="514" y="219" fill="#c4b5fd" font-size="11.5">ipc:tts · WAV</text>

      <rect x="430" y="400" width="168" height="62" rx="19" fill="#0b2730" stroke="#2dd4bf" stroke-width="1.5"/>
      <text x="514" y="428" fill="#f8fafc" font-size="18" font-weight="800">ASR</text>
      <text x="514" y="449" fill="#5eead4" font-size="11.5">ipc:asr · transcripts</text>

      <rect x="220" y="492" width="180" height="62" rx="19" fill="#0e2038" stroke="#60a5fa" stroke-width="1.5"/>
      <text x="310" y="520" fill="#f8fafc" font-size="18" font-weight="800">Vision</text>
      <text x="310" y="541" fill="#93c5fd" font-size="11.5">SAM3 · zCaption</text>

      <rect x="22" y="400" width="168" height="62" rx="19" fill="#241d12" stroke="#fbbf24" stroke-width="1.5"/>
      <text x="106" y="428" fill="#f8fafc" font-size="18" font-weight="800">Decision</text>
      <text x="106" y="449" fill="#fde68a" font-size="11.5">Laya · 250 demos</text>

      <rect x="22" y="170" width="168" height="62" rx="19" fill="#241422" stroke="#fb7185" stroke-width="1.5"/>
      <text x="106" y="198" fill="#f8fafc" font-size="18" font-weight="800">Translate</text>
      <text x="106" y="219" fill="#fecdd3" font-size="11.5">ipc:ct2 · OPUS-MT</text>
    </g>
    <!-- core -->
    <g filter="url(#hs)">
      <circle cx="310" cy="310" r="98" fill="#08192a" stroke="url(#hcore)" stroke-width="3"/>
      <circle cx="310" cy="310" r="80" fill="none" stroke="#22d3ee" stroke-opacity=".35" stroke-width="1.5" stroke-dasharray="4 8"/>
      <circle cx="310" cy="310" r="10" fill="#5eead4" filter="url(#hglow)"/>
      <text x="310" y="302" fill="#f8fafc" font-size="27" font-weight="900">LingoFuse</text>
      <text x="310" y="328" fill="#7dd3fc" font-size="12.5" font-family="'Cascadia Code',Consolas,monospace">LF_Call · C ABI</text>
      <text x="310" y="351" fill="#a5b4fc" font-size="11.5" font-weight="800" letter-spacing="1.2">ONE RUNTIME</text>
    </g>
  </g>
</svg>
"""


def esc(s: str) -> str:
    return escape(s, quote=True)


def render_card(app, lang, prefix):
    c = CATS[app["cat"]]
    zh = lang == "zh"
    title = app["title_zh"] if zh else app["title_en"]
    desc = app["desc_zh"] if zh else app["desc_en"]
    badge = app["badge_zh"] if zh else app["badge_en"]
    cat_label = c[lang]
    link_label = ("打开投稿模板" if zh else "Open submission template") if app.get("cta") else ("查看仓库" if zh else "View repository")
    search_blob = " ".join([title, desc, cat_label, app["id"], " ".join(app["tags"])]).lower()
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in app["tags"])
    cls = "card community" if app.get("cta") else "card"
    return f'''
      <article class="{cls}" data-cat="{app['cat']}" data-search="{esc(search_blob)}">
        <div class="card-media">
          <img src="{prefix}{app['cover']}" alt="{esc(title)}" loading="lazy" decoding="async">
        </div>
        <div class="card-body">
          <div class="card-meta">
            <span class="cat-badge"><i class="cat-dot" style="background:{c['color']}"></i>{esc(cat_label)}</span>
            <span class="badge-right">{esc(badge)}</span>
          </div>
          <h3 class="card-title">{esc(title)}</h3>
          <p class="card-desc">{esc(desc)}</p>
          <div class="tags">{tags}</div>
          <a class="card-link" href="{esc(app['url'])}" target="_blank" rel="noopener">
            <span>{esc(link_label)}</span><span class="arrow">→</span>
          </a>
        </div>
      </article>'''


def build_page(lang):
    zh = lang == "zh"
    L = COPY[lang]
    prefix = "" if zh else "../"
    other_lang, other_href = L["switch"]
    nav = "".join(
        f'<a href="#{nid}">{esc(label)}</a>'
        for label, nid in zip(L["nav"], L["nav_ids"])
    )
    stats = "".join(
        f'<div class="stat"><b>{esc(num)}</b><span>{esc(label)}</span></div>'
        for num, label in L["stats"]
    )
    cat_counts = {}
    for a in APPS:
        cat_counts[a["cat"]] = cat_counts.get(a["cat"], 0) + 1
    chips = [
        f'<button class="chip active" type="button" data-filter="all">{esc(L["filter_all"])}<span class="cnt">{len(APPS)}</span></button>'
    ]
    for key, c in CATS.items():
        if cat_counts.get(key):
            chips.append(
                f'<button class="chip" type="button" data-filter="{key}">{esc(c[lang])}<span class="cnt">{cat_counts[key]}</span></button>'
            )

    cards_html = []
    for a in APPS:
        cards_html.append(render_card(a, lang, prefix))
        if a["cat"] in EXTRAS and not a.get("cta"):
            # only add once per category after last app in that category
            idx = APPS.index(a)
            next_same = any(x["cat"] == a["cat"] for x in APPS[idx + 1:])
            if not next_same:
                links = "".join(
                    f'<a href="{u}" target="_blank" rel="noopener">{n}</a>'
                    for n, u in EXTRAS[a["cat"]]
                )
                cards_html.append(
                    f'\n      <div class="extras" data-extra="{a["cat"]}">{esc(L["extras_label"])}{links}</div>'
                )

    arch_cards = "".join(
        f'<div class="arch-card"><div class="num">{esc(num)}</div><h3><code>{esc(code)}</code></h3><p>{esc(body)}</p></div>'
        for num, code, body in L["arch_cards"]
    )
    tool_steps = "".join(
        f'<div class="toolchain-step"><b>{esc(cmd)}</b>{esc(desc)}</div>'
        for cmd, desc in L["toolchain_steps"]
    )
    steps = "".join(
        f'<div class="step"><div class="step-num">{i+1}</div><h3>{esc(title)}</h3><p>{esc(body)}</p><pre class="code">{esc(code)}</pre></div>'
        for i, (title, body, code) in enumerate(L["quick_steps"])
    )
    submit_steps = "".join(
        f'<div class="submit-step"><div class="snum">{esc(n)}</div><div><b>{esc(t)}</b><span>{esc(d)}</span></div></div>'
        for n, t, d in L["submit_steps"]
    )
    footer_links = "".join(
        f'<a href="{u}" target="_blank" rel="noopener">{esc(n)}</a>'
        for n, u in zip(L["footer_links"], FOOTER_URLS)
    )
    alt = "LingoFuse Apps — real applications built on one cross-language runtime" if not zh else "LingoFuse 应用集锦 — 一个跨语言运行时上的真实应用"
    desc_meta = "Curated gallery of real LingoFuse apps: Z-AgentHub, TTS, ASR, SAM3, zCaption, Laya, CTranslate2 and community builds." if not zh else "LingoFuse 精选应用集锦：Z-AgentHub、TTS、ASR、SAM3、zCaption、Laya、CTranslate2 与社区作品。"
    page_url = SITE if zh else SITE + "en/"
    og_image = "https://passbyyou888.github.io/LingoFuse-Apps/assets/social-preview.png"

    return f'''<!doctype html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{"LingoFuse 应用集锦" if zh else "LingoFuse Apps"}</title>
<meta name="description" content="{esc(desc_meta)}">
<meta property="og:title" content="{'LingoFuse 应用集锦' if zh else 'LingoFuse Apps'}">
<meta property="og:description" content="{esc(desc_meta)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{page_url}">
<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{page_url}">
<link rel="alternate" hreflang="zh-CN" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{prefix}assets/site.css">
</head>
<body>
<header class="site">
  <div class="wrap nav">
    <a class="brand" href="index.html"><span class="brand-mark">LF</span><span>LingoFuse <span style="color:#7dd3fc">Apps</span></span></a>
    <nav class="nav-links">{nav}</nav>
    <div class="nav-right">
      <a class="pill-link" href="{REPO}" target="_blank" rel="noopener">GitHub ↗</a>
      <a class="lang" href="{other_href}">{esc(other_lang)}</a>
    </div>
  </div>
</header>

<main>
  <section class="hero">
    <div class="wrap">
      <div class="hero-grid">
        <div>
          <span class="kicker">{esc(L['hero_kicker'])}</span>
          <h1>{L['hero_title']}</h1>
          <p class="hero-desc">{esc(L['hero_desc'])}</p>
          <div class="cta-row">
            <a class="btn btn-primary" href="#gallery">{esc(L['hero_cta1'])}</a>
            <a class="btn btn-warm" href="{ISSUE_NEW}" target="_blank" rel="noopener">{esc(L['hero_cta2'])}</a>
            <a class="btn btn-ghost" href="{REPO}" target="_blank" rel="noopener">{esc(L['hero_cta3'])}</a>
          </div>
        </div>
        <div>
          <div class="hero-visual">{HERO_SVG}</div>
          <div class="hero-caption">{esc(L['hero_visual_caption'])}</div>
        </div>
      </div>
      <div class="stats">{stats}</div>
    </div>
  </section>

  <div class="divider"></div>

  <section id="gallery">
    <div class="wrap">
      <div class="section-head">
        <span class="kicker">{esc(L['gallery_kicker'])}</span>
        <h2>{esc(L['gallery_title'])}</h2>
        <p class="section-desc">{esc(L['gallery_desc'])}</p>
      </div>
      <div class="controls">
        <div class="filters">{''.join(chips)}</div>
        <div class="search">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#9ab2ca" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg>
          <input id="search" type="search" placeholder="{esc(L['search_placeholder'])}" aria-label="{esc(L['search_placeholder'])}">
        </div>
      </div>
      <div class="result-line"><span>{esc(L['show_text'])} <b id="count">{len(APPS)}</b> / {len(APPS)} {esc(L['result_unit'])}</span></div>
      <div class="grid" id="grid">{''.join(cards_html)}
      </div>
      <div class="empty" id="empty">{esc(L['empty'])}</div>
    </div>
  </section>

  <div class="divider"></div>

  <section id="architecture">
    <div class="wrap">
      <div class="section-head">
        <span class="kicker">{esc(L['arch_kicker'])}</span>
        <h2>{esc(L['arch_title'])}</h2>
        <p class="section-desc">{esc(L['arch_desc'])}</p>
      </div>
      <div class="arch-panel">
        <div class="flow">
          <div class="flow-box"><h4>Applications</h4><div class="flow-items"><span>Z-AgentHub</span><span>TTS-LF</span><span>zASR-*</span><span>SAM3.Pascal</span><span>LayaForPascal</span><span>zCaption-LF</span><span>CTranslate2-LF</span></div></div>
          <div class="flow-arrow">→</div>
          <div class="flow-box"><h4>LingoFuse runtime</h4><div class="flow-items"><span>Z.LingoFuse_Export.pas</span><span>Z.LingoFuse_Core.pas</span><span>Z.Net.C4.LingoFuse.pas</span></div><p style="margin-top:10px">C ABI facade · TLF_App runtime · C4 tunnel transport · LF_Call bridge</p></div>
          <div class="flow-arrow">→</div>
          <div class="flow-box"><h4>Clients</h4><div class="flow-items"><span>Pascal</span><span>Python</span><span>C++</span><span>C#</span><span>TypeScript</span><span>Go</span><span>Rust</span><span>16 languages</span></div></div>
        </div>
        <div class="arch-cards">{arch_cards}</div>
        <div class="toolchain">
          <div class="toolchain-title">{esc(L['toolchain_label'])}<small>{esc(L['toolchain_desc'])}</small></div>
          <div class="toolchain-steps">{tool_steps}</div>
        </div>
        <div class="endpoint-note">
          <b style="color:#9ec9e5;font-weight:700">{esc(L['endpoints_label'])}:</b>
          <code>ipc:tts</code><code>ipc:asr</code><code>ipc:caption</code><code>ipc:ct2</code><code>ipc:laya_service</code><code>sam3_api</code>
          <span>· {esc(L['endpoints_note'])}</span>
        </div>
      </div>
    </div>
  </section>

  <div class="divider"></div>

  <section id="quickstart">
    <div class="wrap">
      <div class="section-head">
        <span class="kicker">{esc(L['quick_kicker'])}</span>
        <h2>{esc(L['quick_title'])}</h2>
      </div>
      <div class="steps-grid">{steps}</div>
    </div>
  </section>

  <section id="submit">
    <div class="wrap">
      <div class="submit-panel">
        <div>
          <span class="kicker" style="border-color:rgba(251,113,133,.4);color:#fecdd3;background:rgba(48,20,35,.55)">{esc(L['submit_kicker'])}</span>
          <h2>{esc(L['submit_title'])}</h2>
          <p class="section-desc">{esc(L['submit_desc'])}</p>
          <div class="submit-actions">
            <a class="btn btn-warm" href="{ISSUE_NEW}" target="_blank" rel="noopener">{esc(L['submit_cta'])}</a>
            <a class="btn btn-ghost" href="{REPO}" target="_blank" rel="noopener">GitHub ↗</a>
          </div>
          <div class="submit-note">{esc(L['submit_note'])}</div>
        </div>
        <div class="submit-steps">{submit_steps}</div>
      </div>
    </div>
  </section>
</main>

<footer class="site">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand">{esc(L['footer_tag'])}</div>
      <div class="footer-links">{footer_links}</div>
    </div>
    <div class="footer-bottom">
      <span>{esc(L['footer_note'])}</span>
      <span>© 2026 LingoFuse Apps</span>
    </div>
  </div>
</footer>
<script src="{prefix}assets/site.js"></script>
</body>
</html>
'''


def main():
    (DOCS / "en").mkdir(parents=True, exist_ok=True)
    (DOCS / "assets").mkdir(parents=True, exist_ok=True)
    (DOCS / "assets" / "site.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    (DOCS / "assets" / "site.js").write_text(JS.strip() + "\n", encoding="utf-8")
    (DOCS / "index.html").write_text(build_page("zh"), encoding="utf-8")
    (DOCS / "en" / "index.html").write_text(build_page("en"), encoding="utf-8")
    favicon = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#22d3ee"/><stop offset="1" stop-color="#818cf8"/></linearGradient></defs><rect width="64" height="64" rx="16" fill="#081426"/><rect x="5" y="5" width="54" height="54" rx="13" fill="url(#f)"/><text x="32" y="42" font-family="Segoe UI,Arial,sans-serif" font-size="27" font-weight="900" text-anchor="middle" fill="#041522">LF</text></svg>"""
    (DOCS / "assets" / "favicon.svg").write_text(favicon, encoding="utf-8")
    print("built docs/index.html, docs/en/index.html")


if __name__ == "__main__":
    main()