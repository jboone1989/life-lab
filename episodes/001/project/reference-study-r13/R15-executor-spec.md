# R15 · 中文旁白实样交付任务（执行智能体）

日期：2026-12-15。制作执行智能体负责实际生成，主编负责验收与选型，出品人批准正式音色。状态 READY_FOR_EXECUTOR，尚未实际派发或产出神经网络配音。

## 1. 目标与输入

将出品人已基本认可的 R13 四场视觉样片的临时 eSpeak 声音替换为自然、稳定、可合法商用的普通话旁白。必须交付真实试听文件和至少一部换声视频，而非仅交方案、代码、安装记录。保留原画面、故事顺序、事实边界及43.2秒基线视频。正式全片及发布不在本任务范围。不得开发新视频引擎、扩大素材库、未经授权付费、模仿真人或上传私人声音。

仓库 https://github.com/jboone1989/life-lab ，main 基线 56b6926050363f2062159c34cd297685478bc57a。先读根 AGENTS.md、README.md、brand-editorial.md、production-standard.md、production-plan.md、STATUS.md，再读 episodes/001/README.md 和本目录 README.md、R14-voice.md、neural_voice.py、render.py。基线 render.py blob c4a203afad5e6a6dbe47452d1d668ceef3578837，原R13提交06920260dead7360812b57c11ef0be9db8a064b6。以 render.py 的 segments 为唯一试听原文，不能重新写作或重建已存在的音频合同。使用 neural_voice.py 的 AST 读取逻辑；不要直接 import render.py（有顶层执行）。

## 2. 实际执行

1. 核对有权限的机器 CPU、RAM、GPU/显存、磁盘、Python、FFmpeg、网络及现有模型缓存。隔离环境，优先已有模型，不买算力、不改全局配置。记录真实环境。
2. 查各模型官方仓库、精确权重模型卡、许可证及推理接口，锁定代码与权重revision。代码许可不等于权重及声音商用权。只用许可明确的预设或原创合成音色，不用真人克隆；商业权利不明确则不作为正式候选。
3. 候选如下，均为试验，不是既定正式选型：
   - Kokoro-82M-v1.1-zh + sherpa-onnx：复用 R14 neural_voice.py，CPU基准。https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh ，https://github.com/k2-fsa/sherpa-onnx 。
   - VoxCPM2：https://github.com/OpenBMB/VoxCPM 。采用官方当前CLI/API，原创音色设计，锁定seed和官方支持的音色保持方式。
   - Qwen3-TTS：https://github.com/QwenLM/Qwen3-TTS 。优先固定预设 CustomVoice 或可保持一致的 VoiceDesign，核实权重及设备要求。
   - CosyVoice 3：https://github.com/FunAudioLLM/CosyVoice 。核查具体权重与音色许可，只用授权预设或可证明合法的合成参考声音。
   能运行则全测；优先获得一个轻量模型与一个高表现力模型。硬件或下载阻塞时记录准确错误，继续其他可行模型。只有一个成功也立即交付，注明对照不足；不以eSpeak冒充神经模型，不为凑齐数量而阻塞有效产出。
4. 同一四段原文，每模型先试第一段，再完整生成四段。测试采用同类成熟男声便于比较（仅为试验配置，非品牌音色决策）。自然、沉稳、口语化、吐字清晰；开场有好奇心，问题处停顿，解释稳定，结论明确。固定音色、记录seed及控制指令，禁止增删词或改变事实。发音修正及文本规范化单独记录；文案问题另提，不混入同文对照。
5. 保留原始无损WAV；统一交付格式48kHz单声道PCM16。试听串联副本使用一致响度处理，目标约-16 LUFS、真峰值≤-1 dBTP，实测报告偏差；保留自然停顿，不用明显变速掩盖问题。不添加音乐音效。成片沿用项目-14 LUFS候选标准，实测而非假定达标。
6. 每模型独立目录 voice-0.wav ... voice-3.wav 与 voice-manifest.json。现有 render.py 要求 audition=false、engine、sid（预设或原创音色标识字符串）、scenes四项，每项 scene=0..3、text完全匹配segments对应首项、sha256匹配实际WAV；音轨非空、同采样率、单声道PCM16。另记模型revision、seed、控制指令、原始/处理后哈希、各段时长、加载/推理耗时、硬件、许可出处。
7. 对首个完整且许可明确的真实候选执行R14换声渲染：
   ```bash
   LIFE_LAB_VOICE_DIR="$PWD/<voice-run>" LIFE_LAB_RENDER_OUT="$PWD/<new-output>" python render.py
   ffmpeg -v error -i <new-output>/reference-study.mp4 -f null -
   ffprobe -v error -show_streams -show_format -of json <new-output>/reference-study.mp4
   ```
   替换实际目录，Windows适配环境变量及合法CJK字体路径。禁止覆盖基线，不锁死43.2秒，用真实音频长度调整画面。检查四场完整、没有明显错位、声音截断、乱码，登记时长、帧数、编码及音频参数；逐句同步未完成则注明。可交两部对照视频，但无需每模型渲染。
8. 执行者自查，不替主编决定正式音色、不宣布G5通过。没有实际听音能力则报告未听，不伪造试听评价。

## 3. 必须交付

建议目录：
```
R15-voice-review/
  README.md                 # 真实交付清单、结果及缺失
  script.txt                # 四段原文
  baseline-espeak.mp4       # 能取得则附，否则注明来源和缺失
  auditions/A.wav           # 四段串联，盲听编号
  auditions/B.wav           # 仅实际生成候选，按实际数量扩展
  runs/<model>/
    voice-0.wav ... voice-3.wav
    voice-manifest.json
    raw/
    license.md
    metrics.json
    run.log
  review-key.md             # 独立的编号-模型-音色映射
  video/<model>.mp4
  video/<model>-ffprobe.json
  reproduce/                # 新增适配脚本、依赖锁及复现命令
  SHA256SUMS
```
返回可直接播放的音频、MP4和可下载完整ZIP，不只给不可达的本机路径。附实际链接、大小、SHA256、源码commit/PR、环境和真实错误。无法上传时保存产物并说明取得方法。源码、非敏感报告提交独立分支 feat/r15-neural-voice-samples，向 main 提PR，不覆盖正式稿；不得提交权重、环境缓存、凭证或私人音频。媒体用用户已授权的附件/Library或受控下载位置交付。渲染受阻时先交音频并标PARTIAL。

## 4. 主编验收（暂定内部生产条件）

技术门槛：实际可解码、无空轨漏段或明显截幅，四段文本及哈希一致，权利有依据；至少一部换声MP4可播放才算音画试验完整。存在文件或通过编译不等于音质合格。

盲听同文、响度一致的编号样本，评估普通话发音、多音字、自然度、语速停顿、语气、段间音色一致性及连续听十分钟的主观意愿；具体缺陷定位到段落/秒数，整改后复听。先满足权利和技术门槛，再比较音质与算力。四段试验不证明十分钟稳定性；选出候选后另做长文本验证。不得编造试听、观众反馈或自评分。用户确认正式声音；既有G5及正式视频、发布权限不变。

## 5. 当前状态

此文件是可直接执行的工作单，不是完成报告。R14已存在候选代码，不重复开发。尚未成功启动远端执行者，无新音频、视频或正式选型。执行者以真实样品交付为完成条件，主编负责后续审查。
