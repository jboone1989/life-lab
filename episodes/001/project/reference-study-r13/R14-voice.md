# R14 · 神经网络中文旁白接入（候选，尚未合成）

2026-12-15。出品人表示 R13 画面基本可接受，主要问题是语言/声音。保留原四场画面、脚本、事实边界和原音轨基线；优先改善普通话配音，不新增视频引擎，不开付费服务，不直接进入正式成片。音色尚未确认。

## 选型
- 首选 CPU 路径 Kokoro-82M-v1.1-zh（模型卡 Apache-2.0，https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh），通过 sherpa-onnx 的多语言 v1.1 包（https://k2-fsa.github.io/sherpa/onnx/tts/all/Chinese-English/kokoro-multi-lang-v1_1.html）。官方文档提供103音色映射、中文词典和Python推理配置。无需真人样本。是否自然需实听。
- 更强表达候选 Qwen3-TTS CustomVoice/VoiceDesign（https://github.com/QwenLM/Qwen3-TTS；https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign），支持语气、情绪等指令控制；算力需求较高，实际机器待测。
- CosyVoice3（https://github.com/FunAudioLLM/CosyVoice）为后续候选，需核查具体权重、参考音频许可与机器性能；MeloTTS（https://github.com/myshell-ai/MeloTTS）是另一CPU候选。不以代码许可代替权重、声音与输出使用权审查。不把 Edge 在线非官方接口当作稳定商用免费服务。不克隆任何真人声音。

## 执行
在有网、可安装依赖的机器上，进入本目录，创建独立 Python 3.11/3.12 环境，安装实际兼容版本：
```bash
python -m pip install sherpa-onnx soundfile numpy pillow cairosvg
# 官方模型包；解压后得到 kokoro-multi-lang-v1_1 目录。模型勿提交Git。
curl -fL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_1.tar.bz2 -o kokoro-multi-lang-v1_1.tar.bz2
tar -xjf kokoro-multi-lang-v1_1.tar.bz2
python neural_voice.py --model-dir kokoro-multi-lang-v1_1 --out audition-male --sid 58 --audition
python neural_voice.py --model-dir kokoro-multi-lang-v1_1 --out audition-female --sid 3 --audition
```
试听两个样本 voice-0.wav（sid 58/3 为官方映射的 zm_009/zf_001，仅试音候选，非已确定最优）。选定实际音色后，以该 SID 生成完整四段，例如：
```bash
python neural_voice.py --model-dir kokoro-multi-lang-v1_1 --out voice-run --sid 58
LIFE_LAB_VOICE_DIR="$PWD/voice-run" LIFE_LAB_RENDER_OUT="$PWD/r14-output" python render.py
ffmpeg -v error -i r14-output/reference-study.mp4 -f null -
```
Windows PowerShell 使用 $env:LIFE_LAB_VOICE_DIR 和 $env:LIFE_LAB_RENDER_OUT 设置环境变量；现有 render.py 的 CJK 字体路径是 Linux 路径，Windows 需显式适配已有合法字体，FFmpeg须在PATH。新输出目录必须不存在，防止覆盖R13。脚本读取原 segments，不改旁白；分段WAV为单声道PCM16；记录引擎版本、模型/音色/音频SHA、每段时长。render.py 检查四段顺序、原文和SHA，以实际样本数重算镜头长度，外部音频模式不退回eSpeak。保留无参数的R13临时音轨路线供比较。新样片不是正式发行音轨；试听后如有文案问题再单独修改与复审。正式混音另测响度与真峰值，逐句音画同步和字幕仍需核对。

## 实测边界
本地无 sherpa-onnx、Kokoro、ONNX Runtime 或缓存模型；pip install sherpa-onnx 返回 No matching distribution found；GitHub release 下载 DNS 超时，Hugging Face DNS 失败。没有产生新神经网络音频。两个源码 py_compile 通过，CLI缺模型时明确报错。用真实R13旧eSpeak四段WAV做输入合同回归：四场帧数[293,332,321,350]完全一致，拼接WAV字节一致；错误原文的manifest被拒绝。这只是音频接入与时长计算验证，未运行神经网络推理、未重渲染完整视频、未验证新音质。下一次在可用机器执行上述命令，先试听再完整渲染。正式视频仍暂停，G5未通过。
