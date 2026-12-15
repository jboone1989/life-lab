# HyperFrames 原生样片 · 源码候选

2026-12-15。使用用户点选的 HyperFrames 插件实际读取 hyperframes、hyperframes-cli、gsap 与 typography 参考，沿用本期视觉设计（见 DESIGN.md）。这三个独立 HTML composition 是连续运动的源代码候选，**没有实际通过 HyperFrames 渲染或预览**。原来 FFmpeg 的临时MP4仍保留在 ../../samples/，不可混称为本工程输出。

## 实际重试结果
- Node v22.16.0 / npm 10.9.2 / FFmpeg / Chromium 已存在。
- npm view hyperframes version --fetch-retries=0 --fetch-timeout=10000：EAI_AGAIN registry.npmjs.org。
- npx --offline hyperframes doctor：ENOTCACHED，无本地缓存。
- LivingRuntime list_projects：内部失败。不能在远端安装或调用。
- 插件提供技能、CLI说明与编排约定，不直接提供一个可调用的渲染服务。house-style.md 未能加载；沿用明确的项目 DESIGN，而非自行改视觉规范。

## 工程与下一步
各目录 S01/S08/S09 内 index.html 是单场原生 composition，按 data-composition-id、明确时长、1920×1080、GSAP paused timeline 与 window.__timelines 注册组织。S01 为原创情境插画运动，S08 为零基线柱图，S09 为节点和约束动画。narration.txt 为短样片旁白候选，不是最终整期旁白。GSAP引用技能示例的3.14.2 CDN版本，运行环境需可访问或下载并锁定本地合法依赖；正式配音和精确字幕暂缺，时长18/19/18秒仅为设计值。

在可联网、具备 Node≥22、FFmpeg 和 Chromium 的实际机器，先用 npx hyperframes --version / doctor 确认环境并锁定版本；然后按已装版本的命令帮助，分别在 S01、S08、S09 执行 lint、validate、inspect（含多个关键时间点）、render --quality draft --output sample.mp4。按插件的 tts --list 确认合法可用的普通话语音，真实合成 narration.txt 后测量实际时长，作为独立 audio clip 加入 composition，按音频重排旁白和字幕，检查再渲染。完成全片之前必须验证播放、连续动画、画面布局、对比、声音自然度、音画同步及素材授权；当前不得标记 G5 通过。
