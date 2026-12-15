# R12 · A02 图文/视频共用源资产试验

用户要求开始准备实际素材，并询问视频制作难度。继承 R11 与 07-visual-design.md，不重做知识研究、不修改现有正文/发布图、不要启动全片。首先验证一个真实文章情境 A02：周末在学习与了解岗位需求之间选择。

![A02 原创矢量候选](A02-study.svg)

## 实际交付

- `A02-study.svg`：1600×900 横版可编辑原创 SVG，完整图无文字，虚构人物与职位列表。墙面/窗景、人物、桌面、道具各有独立 group；人物双臂、时钟指针、屏幕内容及铅笔另有 ID。程序化平面杂志插画候选，不是独立高分辨率水粉生成图；未替换 A02 原发布资产。
- `export_layers.py`：从同一 SVG 实际导出 11 组透明 PNG 和独立 SVG，记录原坐标与裁切边界。窗户、时钟、挂画、植物、椅子、人物、台灯、书、笔记本、电脑、杯子。可用于后续真实内容，不是十一幅独立插画；完整人物含原构图遮挡关系，不能冒称完整骨骼动画。
- `render_sample.py`：12 秒无声动效实验，起始全景，先强调学习笔记，再强调电脑上的岗位列表，后半段缩放并重排同一画面，单独导出的笔记本、电脑图层再次出现在选择旁，最后提示先确认缺少哪种信息。字幕安全区域保留，右侧文字不冒称研究结果。用于验证一份源图可生成静态图、独立道具和横版动效，未新增正式渲染系统。
- 实际本地结果：A02-study.png、11组独立 SVG/PNG、index.json、A02-motion-test.mp4、0/3/6/11.8s抽帧，以及三个源码。完整 ZIP 以本次交付附件和个人 Library 的 `Life Lab R12 - layered visual assets.zip` 持久化；仓库保存三个可复现源码（不依赖该ZIP）。直接克隆仓库 DNS 失败，二进制未推送。

## 复现

在本目录、安装 Pillow / CairoSVG / FFmpeg 和有许可的中文字体的机器运行：

```bash
python export_layers.py
python render_sample.py
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames -show_entries format=duration,size -of json A02-motion-test.mp4
ffmpeg -v error -i A02-motion-test.mp4 -f null -
```

静态 PNG 可用 `python -c "import cairosvg; cairosvg.svg2png(url='A02-study.svg',write_to='A02-study.png')"` 导出。脚本是一次性实验，未来正式制作仍优先既定 HyperFrames/GSAP。无需把本脚本扩展为通用引擎。

## 实测与边界

A02 PNG SHA256 `83e832d4bfdbed496830ec8adb7f1be80afecb3cf7f0ac2ea1ee801402c39091`，MP4 SHA256 `7d6a92fa3140b19c0674c629f7734b6403f21bf0c237a94a77bc871540a15859`。最终 MP4 H.264、1920×1080、30fps、360帧、12.000秒、403446字节；FFmpeg完整解码无报错。抽帧观察后修订首段构图避免侵入底部安全区，并将最后两种选择的道具改用独立图层实际合成。未进行独立审美/连续观看与配音同步验收；没有比较实际生产工时、没有证明节省成本。现有文章与平台图未替换；尚余 A01/A03/A04 艺术候选、8张图的视频重排及真实音频、原生HyperFrames样片。G5仍未通过，文字优先，正式视频仍暂停。
