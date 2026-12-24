# Contributing to LingoFuse Apps

这个仓库是 LingoFuse 应用的公开集锦。欢迎提交你自己做的应用、插件、多语言绑定、工具、Demo 或实验。

This gallery showcases real applications built on LingoFuse. Contributions of apps, plugins, language bindings, tools, demos and experiments are welcome.

## 收录标准 / What qualifies

- 有一个公开仓库，且能编译或能运行。 / A public repository that builds or runs.
- 明确用到了 LingoFuse 的至少一部分：C ABI、JSON ABI、MCP、IPC 端点、网关或官方客户端。 / Clearly uses at least one part of LingoFuse: C ABI, JSON ABI, MCP, an IPC endpoint, a gateway or an official client.
- 提供一句话说明、仓库链接、分类与语言标签；有演示截图更好，没有我们会画一张统一的矢量封面。 / A one-line description, repo link, category and language tags. A demo screenshot is welcome; if you do not have one, we will draw a vector cover in the gallery style.
- 不接受空壳仓库、无法运行的占位项目、只有宣传没有源码的项目。 / Empty shells, non-runnable placeholders and promotion-only repositories without source are not accepted.
- 提交的截图、图片与文字不得包含密码、Token、私钥、内网地址、个人隐私信息或未授权素材。 / Screenshots, images and text must not contain passwords, tokens, private keys, internal network addresses, personal data or unauthorized assets.

## 方式一：通过 Issue 投稿（推荐）

打开 [Submit an app](https://github.com/PassByYou888/LingoFuse-Apps/issues/new?template=submit-app.yml)，填写：

1. Project name（项目名）
2. Repository URL（公开仓库地址）
3. Category（`agents` / `tts` / `asr` / `vision` / `decision` / `community`）
4. One-line description（一句话说明）
5. Language tags（例如 `Pascal, Python`）
6. LingoFuse integration（用到了哪一层或哪个端点）
7. Demo / screenshot link（可选）

维护者核对后会添加卡片并关闭 Issue；需要修改时会直接在 Issue 里回复。

## 方式二：通过 Pull Request 投稿

1. 在 [`tools/build_site.py`](tools/build_site.py) 的 `APPS` 列表中加入一条记录（`cat`、`title_zh`、`title_en`、`desc_zh`、`desc_en`、`tags`、`cover`、`url`）。
2. 把封面图片放到 `docs/assets/shots/` 或 `docs/assets/covers/`，建议 16:10，截图不要带鼠标指针、浏览器工具栏、桌面任务栏、终端里的本机路径或个人信息。
3. 同步更新 `README.md` 与 `README_en.md` 的应用列表。
4. 运行：

```bash
python tools/build_site.py
```

5. 本地检查 `docs/index.html` 与 `docs/en/index.html` 的筛选、搜索和移动端显示，然后提交英文 commit（按逻辑分组，不要逐文件提交）。

## 新建卡片时的字段约定

- `id`：全站唯一的短横线小写标识。
- `cat`：必须是 `agents`、`tts`、`asr`、`vision`、`decision`、`community` 之一。
- `cover`：相对 `docs/` 的路径，例如 `assets/shots/my-app.jpg` 或 `assets/covers/my-app.svg`。
- `url`：公开仓库或官方投稿/发布页，不得指向内网或本机路径。
- 中英文描述都写；缺失时先补全再提交。

## 隐私与素材红线

- 仓库中不得写入内部机器名、主机名、设备代号、CPU/GPU 具体型号与规格、显存/内存/驱动版本、盘符绝对路径、UNC 路径、本机目录、用户名、内网地址、Token 或密钥。
- 演示截图只写通用环境口径，例如 `CPU` / `CUDA`，不要暴露具体硬件配置或内部路径。
- 本仓库的无图项目插画使用原创 SVG 绘制，不含水印；不提交带第三方水印或来源不明的图片。
- 项目名称、源码与截图归各自仓库所有；提交即表示你有权展示所附素材，并同意在本仓库中以索引形式链接和展示。

## 行为约定

- 只做技术展示与讨论，不发布广告、无关链接或人身攻击。
- 维护者可以对分类、文案与封面做编辑以保持全站一致，但会保留原仓库链接与署名指向。
- 发现失效链接、过期说明或素材问题，欢迎直接开 Issue 或 PR 修正。