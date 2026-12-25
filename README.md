# LingoFuse Apps · 应用集锦

> **Z 系开源项目导航**：本项目属于 Z 系开源生态。项目入口 [passbyyou888.github.io/LingoFuse-Apps/](https://passbyyou888.github.io/LingoFuse-Apps/) · 能力与下载总览 [zpascal.net](https://zpascal.net/) · 桌面工作台 [Z-Studio](https://zpascal.net/zstudio.html) · 开源主页 [GitHub @PassByYou888](https://github.com/PassByYou888) · 问题反馈 [Issues](https://github.com/PassByYou888/LingoFuse-Apps/issues)

> 中文版：[README.md](README.md) | English version: [README_en.md](README_en.md)

> **一个跨语言运行时上的真实应用。** 只收录能编译、能运行、有演示的项目。

[![LingoFuse Apps](docs/assets/banner.png)](https://passbyyou888.github.io/LingoFuse-Apps/)

**中文** | [English](README_en.md) | [在线图库](https://passbyyou888.github.io/LingoFuse-Apps/) | [提交你的项目](https://github.com/PassByYou888/LingoFuse-Apps/issues/new?template=submit-app.yml)

[LingoFuse](https://github.com/PassByYou888/LingoFuse) · [LingoFuse-Tools](https://github.com/PassByYou888/LingoFuse-Tools) · [Z-AgentHub](https://github.com/PassByYou888/Z-AgentHub) · [zpascal.net](https://zpascal.net/)

---

## 这个仓库是什么

把已经在跑的 LingoFuse 应用集中到一处：智能体中枢、语音合成、语音识别、视觉分割与图生文、决策引擎、翻译节点，以及社区用户作品。

它解决三个问题：

- **想找现成能力的人**：按分类直接看应用，点进仓库拿源码、模型下载脚本和演示。
- **想接入 LingoFuse 的人**：从真实项目里看服务化范式——端点怎么命名、Pascal 客户端怎么封装、多引擎怎么统一到一套 JSON 信封。
- **已经用 LingoFuse 做了东西的人**：把你的 CLI、GUI、插件、绑定或实验提交到这里，被更多人看见。

在线图库带分类筛选、搜索和移动端适配：**<https://passbyyou888.github.io/LingoFuse-Apps/>**

---

## 视觉预览

<p align="center">
  <img src="docs/assets/shots/z-agenthub.png" alt="Z-AgentHub" width="32%">
  <img src="docs/assets/covers/sam3.svg" alt="SAM3.Pascal" width="32%">
  <img src="docs/assets/covers/ztts-kokoro.svg" alt="zTTS-Kokoro" width="32%">
</p>

<p align="center"><sub>智能体与工具链 · 视觉与图像描述 · 语音合成</sub></p>

> 完整 16 张卡片、真实演示截图与矢量封面见 [在线图库](https://passbyyou888.github.io/LingoFuse-Apps/)。缺图项目使用原创矢量插画，统一视觉语言，不含水印。

---

## 精选应用（15 个自有项目 + 1 个开放投稿位）

### 智能体与工具链

- [Z-AgentHub](https://github.com/PassByYou888/Z-AgentHub)：原生 LingoFuse 服务端 + Lazarus 桌面控制台；MCP、会话、任务编排、多模态、Provider 网关与 16 种语言官方客户端，核心路径 110/110 测试通过。
- [LingoFuse-Tools](https://github.com/PassByYou888/LingoFuse-Tools)：接口生成层。一份 Pascal 单元或 C 头文件，生成 26 ABI 目标、29 JSON ABI 目标、26 MCP 目标及测试、构建脚本、文档。
- **官方多语言 Agent 客户端矩阵**：17 个官方客户端仓库、16 种语言（Pascal、Python、C++、C#、TypeScript、Go、Rust、Java、Kotlin、Ruby、Dart、Nim、Elixir、Julia、Zig、R），共享同一套会话状态、工具注册表与 JSON 契约，入口见 [Z-AgentHub](https://github.com/PassByYou888/Z-AgentHub)。

### 语音合成（TTS）

- [TTS-LF](https://github.com/PassByYou888/TTS-LF)：多引擎 TTS 服务节点 `ipc:tts`，统一 `text / engine / voice / speed` 接口，8 个引擎已启用并验证，输出 WAV，带 Pascal 客户端与 LCL 演示。
- [zTTS-Kokoro](https://github.com/PassByYou888/zTTS-Kokoro)：独立 Kokoro-82M v1.1 后端，103 个说话人、24 kHz、CPU ONNX，10/10 自检。
- [zTTS-MeloTTS](https://github.com/PassByYou888/zTTS-MeloTTS)：独立 MeloTTS 中文后端，CPU / CUDA 双路径、响应式 WebUI、批量文本合成与 Pascal 自检。
- [zTTS-CosyVoice2](https://github.com/PassByYou888/zTTS-CosyVoice2)：独立 CosyVoice2-0.5B 后端，内置参考音色或参考音频零样本克隆，24 kHz WAV，附 Linux 脚本。

### 语音识别（ASR）

- [zASR-SenseVoice](https://github.com/PassByYou888/zASR-SenseVoice)：SenseVoiceSmall 单后端，自动语种检测、ITN、情绪与音频事件标签，WebUI、批量转写、Pascal 客户端。
- [zASR-WhisperCPP](https://github.com/PassByYou888/zASR-WhisperCPP)：Whisper large-v3-turbo GGML 通过 `whisper.cpp` 离线运行，CPU f16，101 个语言选项，返回置信度与段时间戳。
- [zASR-Qwen3-ASR](https://github.com/PassByYou888/zASR-Qwen3-ASR)：Qwen3-ASR 1.7B 离线服务，30+ 语言、自动检测与上下文提示，CPU / CUDA 双路径验证。
- [zASR-FireRedASR2](https://github.com/PassByYou888/zASR-FireRedASR2)：FireRedASR2-AED 单后端，普通话、20+ 方言口音、英语与中英混说，批量转写与自检。
- 同系列还有：[zASR-Whisper](https://github.com/PassByYou888/zASR-Whisper)、[zASR-sherpa-onnx](https://github.com/PassByYou888/zASR-sherpa-onnx)、[zASR-vosk-api](https://github.com/PassByYou888/zASR-vosk-api)。

### 视觉与图像描述

- [SAM3.Pascal](https://github.com/PassByYou888/SAM3.Pascal)：纯 Pascal SAM3 客户端栈 + C++ ggml/GGUF 推理引擎，文本 / 点 / 框提示分割；6 个 `Z.Sam3.*` 单元、61 个 Delphi & Lazarus 演示、59 张实拍截图。
- [zCaption-LF](https://github.com/PassByYou888/zCaption-LF)：本地图生文服务 `ipc:caption`；Florence-2、BLIP、OFA-CN、mPLUG 共 7 个模型，中英文一句话描述；CLI、Studio、Compare 三个演示。

### 决策与翻译

- [LayaForPascal](https://github.com/PassByYou888/LayaForPascal)：Laya 决策引擎的纯 Pascal 客户端栈；8 个核心单元、LingoFuse IPC / HTTP 桥接、250 个 Delphi & Lazarus 演示。
- [CTranslate2-LF](https://github.com/PassByYou888/CTranslate2-LF)：CTranslate2 4.9.4 + OPUS-MT 英中 / 中英翻译节点 `ipc:ct2`；CPU / CUDA 可选，C++ 服务端与 Pascal / Lazarus 客户端。

### 社区作品（开放投稿）

- **你的项目在这里**：不要求成熟产品。应用、插件、多语言绑定、工具、Demo、实验都可以上墙。提交入口：[投稿 Issue 模板](https://github.com/PassByYou888/LingoFuse-Apps/issues/new?template=submit-app.yml)，规则见 [CONTRIBUTING.md](CONTRIBUTING.md)。
- 本页不虚构用户案例；社区作品区只收录有真实公开仓库与可验证链接的项目，从第一条真实投稿开始生长。

---

## 这些应用怎么连在一起

```mermaid
flowchart LR
  subgraph APP["应用层"]
    A1["Z-AgentHub"]
    A2["TTS-LF / zTTS-*"]
    A3["zASR-*"]
    A4["SAM3.Pascal / zCaption-LF"]
    A5["LayaForPascal / CTranslate2-LF"]
  end
  subgraph CORE["LingoFuse 运行时"]
    C1["Z.LingoFuse_Export.pas<br/>C ABI 门面 · cdecl + 不透明句柄"]
    C2["Z.LingoFuse_Core.pas<br/>TLF_App · 模式 · 参数内存"]
    C3["Z.Net.C4.LingoFuse.pas<br/>TC40_LF_Service / SendTunnel / RecvTunnel"]
  end
  subgraph CLIENT["调用方（任意语言）"]
    K1["Pascal / Python / C++ / C#"]
    K2["TypeScript / Go / Rust / Java"]
    K3["... 共 16 种官方 Agent 客户端语言"]
  end
  APP -->|"命名端点<br/>ipc:tts · ipc:asr · ipc:caption<br/>ipc:ct2 · ipc:laya_service · sam3_api"| CORE
  CORE -->|"LF_Call · JSON 信封<br/>JSON 结果 + PNG / WAV 产物"| CLIENT
```

三层分工：

- **C ABI 门面**（`Z.LingoFuse_Export.pas`）：所有跨语言接口只传 `Pointer` / `int64` / `pansichar`，不传记录体、不传对象、不传托管字符串；`cdecl` 导出 + 不透明句柄，使任何语言都能做 FFI。
- **应用运行时**（`Z.LingoFuse_Core.pas`）：`TLF_App` 管理模式、参数内存工具与服务生命周期；每个能力注册成命名端点。
- **C4 隧道传输**（`Z.Net.C4.LingoFuse.pas`）：`TC40_LF_Service`、`TC40_LF_SendTunnel`、`TC40_LF_RecvTunnel` 负责本机与跨进程通信；客户端通过 `LF_Call` 发二进制请求，接收 JSON 结果与二进制产物。

接口生成层 [LingoFuse-Tools](https://github.com/PassByYou888/LingoFuse-Tools) 把一份声明投影到所有目标：`pascal_c_to_abi`（26 个 ABI 目标）、`pascal_c_to_json_abi`（29 个 JSON ABI 目标）、`pascal_c_to_mcp`（26 个 MCP 目标），并同步生成测试、构建脚本与文档。

---

## 快速开始

```bash
git clone https://github.com/PassByYou888/LingoFuse
git clone https://github.com/PassByYou888/LingoFuse-Tools
```

1. 进入你想用的应用仓库，按该仓库 README 下载模型、构建服务并启动端点（例如 `ipc:tts`、`ipc:asr`、`ipc:ct2`、`sam3_api`）。
2. 在调用方使用 LingoFuse 客户端或 `LF_Call` 发送 JSON 信封；调用方不需要链接推理引擎 DLL，也不用关心后端实现语言。
3. 如果你要发布自己的跨语言接口，用 `pascal_c_to_abi` / `pascal_c_to_json_abi` / `pascal_c_to_mcp` 从声明生成调用代码；改声明后重新生成，所有目标一起刷新。

---

## 投稿 / 收录标准

1. 项目有公开仓库，能编译或能运行，并明确用到了 LingoFuse 的某一部分（C ABI、JSON ABI、MCP、网关、IPC 端点或客户端）。
2. 在 [投稿 Issue 模板](https://github.com/PassByYou888/LingoFuse-Apps/issues/new?template=submit-app.yml) 里给出：项目名、仓库链接、分类、一句话说明、语言标签、可选的截图。
3. 维护者核对后加卡片并链接回原仓库；没有截图的入选项目由维护者绘制统一风格的矢量封面。
4. 不接受空壳仓库、无法运行的占位项目、仅宣传无源码的项目，以及含隐私信息或未经授权素材的内容。

完整说明见 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

## 许可与素材

- 本集锦仓库原创内容采用 [MIT License](LICENSE)。
- 各应用名称、源码与演示截图归各自源码仓库所有，遵循其各自许可证；本仓库仅作索引与展示。
- 横幅与无图项目的矢量插画由本仓库用 SVG 原创绘制，不含水印。
