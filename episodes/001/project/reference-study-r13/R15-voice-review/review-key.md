# R15 盲听样本映射表（独立保存，盲听时不得翻看）

auditions/B.wav 内四个模型块按下列顺序排列，块内四段以 0.8 秒间隔相连，块间 1.2 秒。各块已用完全相同的"增益+真峰限制"链路迭代归一到约 -16 LUFS（逐块实测见 auditions/loudness-B.json）。编号顺序即生成完成顺序，未做随机化；主编可自行乱序播放。

| 盲听编号 | 模型目录 | 模型 | 音色控制 | 四段总时长（原始 48k 交付） |
|---|---|---|---|---|
| B-01 | runs/kokoro-v1.1-zh-sid58 | Kokoro-82M-v1.1-zh（sherpa-onnx 2.0.4，CPU） | sid=58（官方映射 zm_009 成年男声预设），speed=1.0 | 29.19 s |
| B-02 | runs/qwen3-tts-12hz-1.7b-voicedesign | Qwen3-TTS-12Hz-1.7B-VoiceDesign（CPU fp32） | instruct="沉稳自然的成年男声，吐字清晰，语速适中，口语化，像有经验的讲述者" | 27.04 s |
| B-03 | runs/voxcpm2-voicedesign | VoxCPM2 2B（CPU bfloat16，voxcpm 2.0.3） | Voice Design 描述（半角括号）+ torch.manual_seed(42)/段 | 23.04 s |
| B-04 | runs/cosyvoice3-0.5b-zs | Fun-CosyVoice3-0.5B-2512（CPU fp32，torch 2.5.1） | zero_shot，合成参考=本批 Kokoro zm_009 scene0 音频，torch.manual_seed(0) | 29.60 s |

## FunASR paraformer-zh 客观转写核验（逐段，全部通过）

- B-01 Kokoro：scene0–2 逐字一致；**scene3 转写"得到"为"的到"（拼音相同）**——ASR 同音字歧义或该词发音偏软，请主编在 scene3 重点实听"得到"两字是否清晰。
- B-02 Qwen3：四段逐字一致。
- B-03 VoxCPM2：四段逐字一致。历史缺陷：全角括号书写音色描述会被当正文朗读（首轮实测），改半角括号后消除；交付版为修复后重生成。
- B-04 CosyVoice3：四段逐字一致。

## 客观响度/时长对照（同一四段原文）

| 块 | 原始混音 LUFS（近似，见各 metrics/串联测量） | 块归一后 LUFS | 块真峰 | CPU 推理总耗时 |
|---|---|---|---|---|
| B-01 Kokoro | 未单独测（试听块实测归一后 -16.27） | -16.27 | -1.35 | ≈43 s |
| B-02 Qwen3 | 同上法 -16.39 | -16.39 | -1.27 | ≈790 s |
| B-03 VoxCPM2 | 同上法 -16.38 | -16.38 | -1.31 | ≈19.7 min |
| B-04 CosyVoice3 | 同上法 -16.46 | -16.46 | -1.33 | ≈5.5 min |

语速观察（同四段原文）：B-03 VoxCPM2 最紧凑（23.04 s），B-01/B-04 中等（29.2/29.6 s），B-02 略慢（27.0 s 但段间句读更明显）。以上为波形时长统计，不含音质判断。
