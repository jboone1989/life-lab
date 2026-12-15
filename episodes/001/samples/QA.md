# No.001 三段技术样片 · 2026-12-15

状态：技术验证（未通过G5成片美术/音质门禁）。目的仅为测试三种视觉信息结构、临时配音、文字渲染、编码和交付链。

## 环境与复用
HyperFrames 官方 CLI 文档 https://github.com/heygen-com/hyperframes/blob/main/docs/packages/cli.mdx 已核对；本地 npm view hyperframes version --fetch-retries=0 返回 EAI_AGAIN，未获得包版本、未实际运行 HyperFrames。没有换长期制作架构。临时样片用已安装 FFmpeg 7.1.5、Pillow、eSpeak 普通话和系统 Noto Sans CJK SC；不新增通用视频平台。eSpeak 是临时合成音，不代表自然旁白或最终商用音色。未使用外部音乐、照片或他人频道素材；正式版须重新核查音色和素材许可。

## 实际生成的文件
| 场景 | 内容 | 秒 | 字节 | 编码 |
|---|---|---:|---:|---|
| S01 | 同时投入三小时的假设情境 | 18.587696 | 1500831 | H.264/AAC |
| S08 | 5,172名客服的产出研究，100→115，不是工资 | 19.538333 | 1464766 | H.264/AAC |
| S09 | 五环节与外部约束 | 17.29 | 1565688 | H.264/AAC |

三段均经 ffprobe 实测1920×1080、30fps、AAC 48kHz，并经 ffmpeg 全量解码到 null 未报错。第二/三段首轮时长超限，精简短旁白后重新渲染，现均在10–20秒内。查看了各段第12秒的抽帧，中文、来源及数字可读，无明显遮挡。只实现了分段呈现和淡入，不是高质量连续动画；配音自然度、逐字同步、音量/真峰值、全片视觉节奏未做听看验收，不得标记 SAMPLE_READY/VIDEO_READY。

## 复现与存储
本目录 render_samples.py 是本次实际执行的源代码，sample-metadata.json 记录 ffprobe 和每段SHA-256。运行 python render_samples.py（依赖本地Pillow、FFmpeg、eSpeak、Noto CJK字体路径），输出三个MP4。不同软件版本的编码可能产生不同字节，不能要求跨环境哈希一致。
实际MP4、预览帧、源码、metadata的ZIP已持久化到出品人的 ChatGPT 私有 Library，路径 /life-lab/episodes/001/samples/life-lab-001-samples.zip；ZIP SHA-256 b593f6d4c23fa2a012eea941665caf848f6b02702dd7fe05bf9c88c9b3d8d56b。遵循仓库的大媒体存储规则，不将二进制视频直接放入公开Git历史。该路径需出品人权限，不是公共下载链接。

## 正式样片剩余门禁
取得可运行的锁定版 HyperFrames 或记录合法可用的 Remotion 替代；制作真实情境插画与连续动态图解；使用有明确许可的自然普通话音色，依据实际时长重新锁定字幕；逐场试听、检查音画同步、响度、全帧和许可，按事实表与新版叙事门禁独立审查。
