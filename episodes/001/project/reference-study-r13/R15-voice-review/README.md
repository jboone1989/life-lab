# R15 · 中文旁白实样交付（执行智能体实际产出）

日期：2026-12-15。执行者：制作执行智能体（Claude Code，Windows 11 本机）。状态：**音频与视频实样已交付，待主编盲听审查与选型**；正式音色由出品人确认。本目录是 R15-executor-spec.md 要求的真实样品交付，不是方案或代码报告。

## 硬件与环境（真实记录）

Windows 11 家庭中文版，Python 3.11.9（两个隔离 venv，未改全局配置），CPU 推理（无 NVIDIA GPU，Intel Arc 核显未启用），32GB RAM，D 盘可用 356GB。网络：GitHub/HF API 可达，HF 大文件 CDN 停滞（改用 ModelScope）；PyPI 直连部分包超时（改用清华镜像）。模型权重不提交 Git，保存在本机 D:\r15-work\models\。

## 实际交付清单

```
R15-voice-review/
  README.md                    本文件
  script.txt                   四段原文（AST 提取自 render.py segments，未改一字）
  auditions/B.wav              四候选盲听串联（48kHz 单声道 PCM16，约-16.3 LUFS，TP≤-1.27）
  auditions/loudness-B.json    逐块响度处理与实测记录
  runs/kokoro-v1.1-zh-sid58/   voice-0..3.wav（48k PCM16）+ voice-manifest.json
                               + raw/（24k 原始无损）+ license.md + metrics.json + run.log
  runs/qwen3-tts-12hz-1.7b-voicedesign/   同上结构
  runs/voxcpm2-voicedesign/               同上结构
  runs/cosyvoice3-0.5b-zs/                同上结构
  review-key.md                盲听编号-模型映射（盲听时不得翻看）
  video/kokoro-v1.1-zh-sid58.mp4        33.5 秒换声视频，实测 -14.80 LUFS / TP -1.19 dBTP
  video/kokoro-v1.1-zh-sid58-ffprobe.json
  video/qwen3-tts-12hz-1.7b-voicedesign.mp4   31.3 秒换声视频，实测 -14.58 LUFS / TP -1.11 dBTP
  video/qwen3-tts-12hz-1.7b-voicedesign-ffprobe.json
  reproduce/                   prepare_voice_run.py、build_auditions.py、
                               generate_voxcpm.py、generate_qwen_tts.py、
                               generate_cosyvoice3.py、make_sha256sums.py、
                               requirements-lock-main-venv.txt、
                               requirements-lock-cosy-venv.txt
  SHA256SUMS                   全部交付文件哈希
```

## 四模型同文试音结果（同一四段原文，均为试验配置而非品牌音色决策）

| 模型 | 许可 | 音色方式 | 四段总时长 | CPU 推理 | 转写核验 |
|---|---|---|---|---|---|
| Kokoro-82M-v1.1-zh | Apache-2.0（模型+sherpa-onnx） | 预设 sid=58 zm_009 | 29.19 s | ≈43 s | 逐字一致（scene3"得到"同音字观察点） |
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | Apache-2.0 | 自然语言 instruct | 27.04 s | ≈13 min | 四段逐字一致 |
| VoxCPM2（2B） | Apache-2.0（权重+代码） | Voice Design 描述+seed | 23.04 s | ≈19.7 min | 四段逐字一致 |
| Fun-CosyVoice3-0.5B-2512 | Apache-2.0（权重+代码） | zero_shot 合成参考 | 29.60 s | ≈5.5 min | 四段逐字一致 |

试听文件：auditions/B.wav（盲听）；映射在 review-key.md。每模型完整技术参数、逐段哈希与耗时见各 runs/*/voice-manifest.json、metrics.json、run.log。

## 换声视频

- 按 Spec 对首批两个完整候选渲染了对照视频（Kokoro、Qwen3）。画面为 R13 原基线（render.py 未改渲染逻辑，仅按 Spec 增加 Windows 字体路径环境变量适配，Linux 默认值不变）；时长由真实音频驱动（基线 43.2 秒 → 33.5/31.3 秒，不锁死时长）。
- 两部视频音频按项目 -14 LUFS 候选标准做了"增益+真峰限制"归一，实测值见上；Kokoro 偏差 0.80 dB、Qwen3 偏差 0.58 dB（继续加增益需更强峰值限制，有可闻压损风险，故保留实测偏差并如实报告）。
- 全片 ffmpeg -f null - 解码通过，ffprobe JSON 随附。

## 缺失与边界（如实报告）

- auditions/A.wav（基线 eSpeak 参考块）与 baseline-espeak.mp4（R13 原基线视频）：**缺失**。原因：R13 原始 MP4 未推送二进制且本机无该附件；本机提取安装的 espeak-ng 1.52.0（MSI 管理员抽取，未改全局配置）连 `--version` 都段错误（0xC0000005），无法复现基线 eSpeak 音轨。盲听因此只有四个神经候选，无临时音轨锚点。
- 未渲染 VoxCPM2/CosyVoice3 视频：Spec 明确"无需每模型渲染"，对照视频限于两个完整候选。
- 逐句音画同步、字幕、自然停顿的听感评价、十分钟连续收听稳定性：未做/未听。执行智能体无实际听音能力，本目录不含任何音质主观评价；一切音质判断由主编盲听完成（B.wav + review-key.md）。
- VoxCPM2 历史缺陷记录：全角括号音色描述会被朗读（已修复并用 FunASR 转写验证）；该发现与其余全部真实错误逐字记录于各 run.log。
- CosyVoice3 参考音频为本批 Kokoro 合成语音（合法合成参考，非真人克隆）；torch 版本依赖矩阵（2.15 退化生成 / 2.3.1 缺 flex_attention / 2.5.1 可用）完整记录于其 run.log。
- Qwen3-TTS/VoxCPM2/CosyVoice3 的 instruct/描述均为试验男声配置，未做音色品牌化调优；正式音色选型与十分钟长文本验证属后续轮次。

## 复现方法（本机实测命令）

见 reproduce/README.md 与各 run.log。关键链路：`generate_*.py --audition`（首段试音）→ 完整四段 → `prepare_voice_run.py`（48k 合同适配+重签 manifest）→ `build_auditions.py`（盲听串联）→ `render.py`（LIFE_LAB_VOICE_DIR/LIFE_LAB_RENDER_OUT 环境变量换声渲染）→ `make_sha256sums.py`。

## 边界声明

本目录由执行智能体产出，不构成主编验收或 G5 通过；不改变文字优先、发布权限与既定技术路线。模型权重、环境缓存、凭证一律未提交。
