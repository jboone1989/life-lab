# VoxCPM2 许可出处（2026-12-15 实查）

- 模型权重：openbmb/VoxCPM2，https://huggingface.co/openbmb/VoxCPM2 （经 ModelScope OpenBMB/VoxCPM2 下载，2026-12-15）；官方 README 标注"权重和代码基于 Apache-2.0 协议发布，免费商用"。
- 推理包：voxcpm 2.0.3（PyPI wheel）+ 源码仓库 https://github.com/OpenBMB/VoxCPM （Apache-2.0）。
- 音色：Voice Design 模式，由固定自然语言描述（"(成熟沉稳的中文男声，吐字清晰，语速自然，口语化，像有经验的讲述者)"）生成原创合成音色，torch.manual_seed(42) 锁定随机源；不使用真人录音、不做声音克隆。
- 已知实现差异：voxcpm 2.0.3 wheel 的 generate() 无 seed 参数（仓库 README 面向更新版本），且括号音色描述需使用半角括号——全角（）会被模型当作正文朗读（本轮实测发现，FunASR 转写证实）。
- 商用边界：Apache-2.0 允许商业使用，需保留许可与归属声明；代码许可不替代对输出内容的合规审查。本文件记录出处与边界，不构成法律意见；正式商用前应复核上游仓库最新许可文本。
