# LingoFuse Apps · Showcase

> **Z-series open-source navigation**: this project is part of the Z-series open-source ecosystem. Project entry [passbyyou888.github.io/LingoFuse-Apps/](https://passbyyou888.github.io/LingoFuse-Apps/) · Capability and download overview [zpascal.net](https://zpascal.net/) · Desktop workbench [Z-Studio](https://zpascal.net/zstudio.html) · GitHub [@PassByYou888](https://github.com/PassByYou888) · Feedback [Issues](https://github.com/PassByYou888/LingoFuse-Apps/issues)

> Chinese version: [README.md](README.md) | English version: [README_en.md](README_en.md)

> **Real applications built on one cross-language runtime.** Every entry compiles, runs and ships with a demo.

[![LingoFuse Apps](docs/assets/banner.png)](https://passbyyou888.github.io/LingoFuse-Apps/en/)

[Chinese](README.md) | **English** | [Live gallery](https://passbyyou888.github.io/LingoFuse-Apps/en/) | [Submit your app](https://github.com/PassByYou888/LingoFuse-Apps/issues/new?template=submit-app.yml)

[LingoFuse](https://github.com/PassByYou888/LingoFuse) · [LingoFuse-Tools](https://github.com/PassByYou888/LingoFuse-Tools) · [Z-AgentHub](https://github.com/PassByYou888/Z-AgentHub) · [zpascal.net](https://zpascal.net/)

---

## What is this repository?

A single place for LingoFuse applications already in use: an agent hub, text-to-speech, speech recognition, segmentation and image captioning, decision engines, translation nodes and community builds.

It serves three audiences:

- **People looking for ready capabilities**: browse by category, open a repository, grab the source, model downloader scripts and demos.
- **People integrating LingoFuse**: see real service patterns — endpoint naming, Pascal client units, multi-engine adapters behind one JSON envelope.
- **People who built something with LingoFuse**: submit your CLI, GUI, plugin, binding or experiment and get it on the wall.

The live gallery includes category filters, search and a mobile layout: **<https://passbyyou888.github.io/LingoFuse-Apps/en/>**

---

## Visual preview

<p align="center">
  <img src="docs/assets/shots/z-agenthub.png" alt="Z-AgentHub" width="32%">
  <img src="docs/assets/covers/sam3.svg" alt="SAM3.Pascal" width="32%">
  <img src="docs/assets/covers/ztts-kokoro.svg" alt="zTTS-Kokoro" width="32%">
</p>

<p align="center"><sub>Agents &amp; tooling · Vision &amp; captioning · Text-to-speech</sub></p>

> The [live gallery](https://passbyyou888.github.io/LingoFuse-Apps/en/) has all 16 cards with real demo screenshots and vector covers. Projects without a screenshot use original vector artwork in one visual language, with no watermark.

---

## Featured applications (15 first-party builds + 1 open community slot)

### Agents & tooling

- [Z-AgentHub](https://github.com/PassByYou888/Z-AgentHub): native LingoFuse server plus a Lazarus desktop console; MCP, sessions, orchestration, multimodal input, provider gateway and 16 official language clients, with 110/110 core tests passing.
- [LingoFuse-Tools](https://github.com/PassByYou888/LingoFuse-Tools): interface generation layer. One Pascal unit or C header generates 26 ABI targets, 29 JSON ABI targets and 26 MCP targets, plus tests, build scripts and documentation.
- **Official agent client matrix**: 17 official client repositories across 16 languages (Pascal, Python, C++, C#, TypeScript, Go, Rust, Java, Kotlin, Ruby, Dart, Nim, Elixir, Julia, Zig, R), sharing session state, tool registry and one JSON contract. Entry point: [Z-AgentHub](https://github.com/PassByYou888/Z-AgentHub).

### Text-to-speech (TTS)

- [TTS-LF](https://github.com/PassByYou888/TTS-LF): multi-engine TTS node on `ipc:tts` with one `text / engine / voice / speed` API; eight engines enabled and verified, WAV output, Pascal client and LCL demos.
- [zTTS-Kokoro](https://github.com/PassByYou888/zTTS-Kokoro): standalone Kokoro-82M v1.1 backend, 103 voices, 24 kHz, CPU ONNX, 10/10 self-test.
- [zTTS-MeloTTS](https://github.com/PassByYou888/zTTS-MeloTTS): standalone MeloTTS Chinese backend with CPU/CUDA paths, responsive WebUI, batch synthesis and a Pascal self-test.
- [zTTS-CosyVoice2](https://github.com/PassByYou888/zTTS-CosyVoice2): standalone CosyVoice2-0.5B backend with a built-in reference voice or reference-audio zero-shot cloning, 24 kHz WAV and Linux scripts.

### Speech recognition (ASR)

- [zASR-SenseVoice](https://github.com/PassByYou888/zASR-SenseVoice): single-backend SenseVoiceSmall service with automatic language detection, ITN, emotion and audio-event tags, WebUI, batch transcription and Pascal client.
- [zASR-WhisperCPP](https://github.com/PassByYou888/zASR-WhisperCPP): Whisper large-v3-turbo GGML running offline through `whisper.cpp`, CPU f16, 101 accepted language values, confidence and segment timestamps.
- [zASR-Qwen3-ASR](https://github.com/PassByYou888/zASR-Qwen3-ASR): offline Qwen3-ASR 1.7B service with 30+ languages, automatic detection and context hints, verified on CPU and CUDA.
- [zASR-FireRedASR2](https://github.com/PassByYou888/zASR-FireRedASR2): FireRedASR2-AED single backend for Mandarin, 20+ dialects and accents, English and code-switching, with batch transcription and self-tests.
- More in the series: [zASR-Whisper](https://github.com/PassByYou888/zASR-Whisper), [zASR-sherpa-onnx](https://github.com/PassByYou888/zASR-sherpa-onnx), [zASR-vosk-api](https://github.com/PassByYou888/zASR-vosk-api).

### Vision & captioning

- [SAM3.Pascal](https://github.com/PassByYou888/SAM3.Pascal): pure Pascal SAM3 client stack with a C++ ggml/GGUF inference engine; text, point and box prompts; six `Z.Sam3.*` units, 61 Delphi & Lazarus demos and 59 real screenshots.
- [zCaption-LF](https://github.com/PassByYou888/zCaption-LF): local image-to-caption service on `ipc:caption`; seven models across Florence-2, BLIP, OFA-CN and mPLUG, Chinese and English one-sentence captions; CLI, Studio and Compare demos.

### Decision engines & translation

- [LayaForPascal](https://github.com/PassByYou888/LayaForPascal): pure Pascal client stack for the Laya decision engine; eight core units, LingoFuse IPC/HTTP bridges and 250 Delphi & Lazarus demos.
- [CTranslate2-LF](https://github.com/PassByYou888/CTranslate2-LF): CTranslate2 4.9.4 + OPUS-MT English–Chinese translation node on `ipc:ct2`; selectable CPU/CUDA backends, C++ server and Pascal/Lazarus client.

### Community builds (open call)

- **Your project here**: finished product not required. Apps, plugins, language bindings, tools, demos and experiments are welcome. Start with the [submission issue template](https://github.com/PassByYou888/LingoFuse-Apps/issues/new?template=submit-app.yml); rules are in [CONTRIBUTING.md](CONTRIBUTING.md).
- No invented community cases. The community section only lists projects with a real public repository and a verifiable link, growing from the first genuine submission.

---

## How these apps connect

```mermaid
flowchart LR
  subgraph APP["Applications"]
    A1["Z-AgentHub"]
    A2["TTS-LF / zTTS-*"]
    A3["zASR-*"]
    A4["SAM3.Pascal / zCaption-LF"]
    A5["LayaForPascal / CTranslate2-LF"]
  end
  subgraph CORE["LingoFuse runtime"]
    C1["Z.LingoFuse_Export.pas<br/>C ABI facade · cdecl + opaque handles"]
    C2["Z.LingoFuse_Core.pas<br/>TLF_App · modes · argument memory"]
    C3["Z.Net.C4.LingoFuse.pas<br/>TC40_LF_Service / SendTunnel / RecvTunnel"]
  end
  subgraph CLIENT["Callers (any language)"]
    K1["Pascal / Python / C++ / C#"]
    K2["TypeScript / Go / Rust / Java"]
    K3["... 16 official agent client languages"]
  end
  APP -->|"named endpoints<br/>ipc:tts · ipc:asr · ipc:caption<br/>ipc:ct2 · ipc:laya_service · sam3_api"| CORE
  CORE -->|"LF_Call · JSON envelope<br/>JSON result + PNG / WAV artifacts"| CLIENT
```

Three layers:

- **C ABI facade** (`Z.LingoFuse_Export.pas`): every cross-language interface passes only `Pointer` / `int64` / `pansichar` — no records, no objects, no managed strings. `cdecl` exports plus opaque handles make FFI possible from any language.
- **Application runtime** (`Z.LingoFuse_Core.pas`): `TLF_App` manages modes, argument-memory helpers and service lifecycle; each capability is registered as a named endpoint.
- **C4 tunnel transport** (`Z.Net.C4.LingoFuse.pas`): `TC40_LF_Service`, `TC40_LF_SendTunnel` and `TC40_LF_RecvTunnel` handle local and cross-process communication; clients send a binary request through `LF_Call` and receive JSON results plus binary artifacts.

The interface generation layer [LingoFuse-Tools](https://github.com/PassByYou888/LingoFuse-Tools) projects one declaration onto every target: `pascal_c_to_abi` (26 ABI targets), `pascal_c_to_json_abi` (29 JSON ABI targets) and `pascal_c_to_mcp` (26 MCP targets), along with tests, build scripts and docs.

---

## Quickstart

```bash
git clone https://github.com/PassByYou888/LingoFuse
git clone https://github.com/PassByYou888/LingoFuse-Tools
```

1. Open the application repository you want, download its model, build and start the service endpoint (for example `ipc:tts`, `ipc:asr`, `ipc:ct2`, `sam3_api`).
2. From any client, use the LingoFuse client library or `LF_Call` to send a JSON envelope. Callers never link an inference engine DLL and never care which language implements the backend.
3. To publish your own cross-language API, generate call code from a declaration with `pascal_c_to_abi`, `pascal_c_to_json_abi` or `pascal_c_to_mcp`. Change the declaration, regenerate, and every target stays in lockstep.

---

## Submission / inclusion criteria

1. The project has a public repository, builds or runs, and clearly uses part of LingoFuse (C ABI, JSON ABI, MCP, gateway, IPC endpoint or client).
2. Fill in the [submission issue template](https://github.com/PassByYou888/LingoFuse-Apps/issues/new?template=submit-app.yml): project name, repository URL, category, one-line description, language tags and an optional screenshot.
3. A maintainer verifies it, adds a card and links back to the repository. Selected projects without a screenshot get an original vector cover in the gallery's visual style.
4. Empty shells, non-runnable placeholders, promotion-only repositories without source, and content with private data or unauthorized assets are not accepted.

Full details: [CONTRIBUTING.md](CONTRIBUTING.md).

---

## License & assets

- Original content in this gallery repository is released under the [MIT License](LICENSE).
- Application names, source code and demo screenshots belong to their respective repositories and follow their own licenses; this repository only indexes and showcases them.
- The banner and vector illustrations for projects without screenshots are original SVG artwork created for this gallery, with no watermark.
