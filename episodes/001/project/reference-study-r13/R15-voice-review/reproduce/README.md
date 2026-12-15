# R15 复现说明（本机实测）

所有命令在 Git Bash / Windows 11 / Python 3.11.9 实际执行过；两个隔离 venv 的完整依赖锁见 requirements-lock-*.txt。模型权重目录以 D:\r15-work\models\ 为例，权重不提交 Git。

## 0. 依赖安装（清华镜像；HF 大文件用 ModelScope）

```sh
python -m venv D:/r15-work/venv && D:/r15-work/venv/Scripts/python.exe -m pip install torch --index-url https://download.pytorch.org/whl/cpu
D:/r15-work/venv/Scripts/python.exe -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple sherpa-onnx soundfile numpy pillow cairosvg huggingface_hub voxcpm qwen-tts funasr modelscope
# CosyVoice 专用 venv（依赖矩阵敏感，逐包记录见 runs/cosyvoice3-0.5b-zs/run.log）：
python -m venv D:/r15-work/venv-cosy
D:/r15-work/venv-cosy/Scripts/python.exe -m pip install torch==2.5.1 torchaudio==2.5.1 --index-url https://download.pytorch.org/whl/cpu
D:/r15-work/venv-cosy/Scripts/python.exe -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple "transformers==4.51.3" "diffusers==0.29.0" conformer HyperPyYAML omegaconf librosa soundfile wetext inflect pydantic modelscope onnxruntime openai-whisper lightning hydra-core gdown einops packaging scipy tqdm tiktoken pyyaml pyarrow x-transformers wget networkx rich protobuf onnx matplotlib pyworld
git clone https://github.com/FunAudioLLM/CosyVoice.git && cd CosyVoice && git submodule update --init --recursive
# 权重（ModelScope 国内可达）：
#   OpenBMB/VoxCPM2 -> D:/r15-work/models/VoxCPM2-ms
#   Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign -> D:/r15-work/models/Qwen3-TTS-VD-ms
#   FunAudioLLM/Fun-CosyVoice3-0.5B-2512 -> D:/r15-work/models/Fun-CosyVoice3-0.5B
#   Kokoro 包: https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/kokoro-multi-lang-v1_1.tar.bz2
# CJK 字体（R13 视觉基线）：notofonts/noto-cjk Sans/OTC NotoSansCJK-{Regular,Bold}.ttc
# FFmpeg: BtbN win64-gpl 静态构建（render.py 用）；cairosvg 需 GTK3 DLL（wingtk/gvsbuild release zip，bin 加入 PATH）
```

## 1. 生成（每模型先 --audition 首段试音，再完整四段）

```sh
cd episodes/001/project/reference-study-r13
# Kokoro（主 venv）
V/Scripts/python.exe neural_voice.py --model-dir D:/r15-work/models/kokoro-multi-lang-v1_1 --out D:/r15-work/gen/kokoro-sid58-full --sid 58
# VoxCPM2（主 venv；注意音色描述用半角括号）
V/Scripts/python.exe R15-voice-review/reproduce/generate_voxcpm.py --model-dir D:/r15-work/models/VoxCPM2-ms --out D:/r15-work/gen/voxcpm2-full-ascii
# Qwen3-TTS（主 venv）
V/Scripts/python.exe R15-voice-review/reproduce/generate_qwen_tts.py --model-dir D:/r15-work/models/Qwen3-TTS-VD-ms --out D:/r15-work/gen/qwen-tts-full
# CosyVoice3（cosy venv + CosyVoice repo 路径）
V/Scripts/python.exe R15-voice-review/reproduce/generate_cosyvoice3.py --model-dir D:/r15-work/models/Fun-CosyVoice3-0.5B --ref-wav <kokoro-run>/raw/voice-0.wav --repo-root D:/r15-work/CosyVoice --out D:/r15-work/gen/cosyvoice3-full
```

## 2. 48kHz 交付合同适配（重采样、manifest 重签、metrics）

```sh
V/Scripts/python.exe R15-voice-review/reproduce/prepare_voice_run.py --raw <gen-run> --out R15-voice-review/runs/<model> --model <name> --revision <repo-url> [--license-src <md>]
```

## 3. 盲听串联（统一增益+真峰限制链，逐块实测）

```sh
V/Scripts/python.exe R15-voice-review/reproduce/build_auditions.py --out R15-voice-review/auditions/B.wav --label B --run <runs-dir> ...
```

## 4. 换声视频渲染（R14 合同，禁止覆盖基线）

```sh
export PATH="<ffmpeg-bin>:<gtk-bin>:$PATH"
export LIFE_LAB_VOICE_DIR="$PWD/R15-voice-review/runs/<model>"
export LIFE_LAB_RENDER_OUT="<new-empty-dir>"
export LIFE_LAB_FONT_REGULAR="D:/r15-work/fonts/NotoSansCJK-Regular.ttc"
export LIFE_LAB_FONT_BOLD="D:/r15-work/fonts/NotoSansCJK-Bold.ttc"
python render.py
ffmpeg -v error -i "$LIFE_LAB_RENDER_OUT/reference-study.mp4" -f null -
```

## 5. 哈希清单

```sh
V/Scripts/python.exe R15-voice-review/reproduce/make_sha256sums.py
```

已知 Windows 坑（真实踩过）：CairoSVG 需 GTK3 运行库 DLL；render.py 字体路径需环境变量覆盖（本分支已加，Linux 默认不变）；sherpa-onnx 2.x 忽略 kokoro-data_dir（警告无害）；voxcpm 2.0.3 无 seed 参数且音色描述必须半角括号；CosyVoice3 依赖矩阵见 run.log。
