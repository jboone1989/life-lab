# No.001 · 共享视觉母资产

本目录保存文章与视频可以共同引用的规范化视觉母资产。权威登记见 [manifest.json](manifest.json)。

## 当前母资产

| Asset ID | 文件 | 尺寸 | 当前文章位置 | 视频目标页 |
|---|---|---:|---|---|
| IMG-001-01-HERO-REVIEW | [IMG-001-01-HERO-REVIEW.webp](masters/IMG-001-01-HERO-REVIEW.webp) | 1672×941 | 开篇 | P01 |
| IMG-001-02-COUPLE-BUDGET | [IMG-001-02-COUPLE-BUDGET.webp](masters/IMG-001-02-COUPLE-BUDGET.webp) | 1672×941 | 第二节 | P04 |

两张图片来自 No.001 Demo v2 源归档的原始AI生成PNG，规范化为 WebP quality 88，作为唯一母文件提交到 Git。原始PNG SHA-256、规范化WebP SHA-256、来源归档及归档成员均记录在manifest中。文章HTML和GitHub图文版已经引用这些WebP母文件。

## 复用原则

- 文章和视频引用相同 asset ID 与同一母文件；媒介比例不同，只创建可追溯的裁切/尺寸派生物。
- 不把同一张照片在同一作品中无意义重复；跨文章与视频复用是目标。
- 知识图优先复用 `episodes/001/layout/figures/` 中的可编辑SVG母源；视频从同一SVG渲染或制作分层动画。
- 图片是虚构AI情境，不是纪实照片、人物证言或研究证据。
- 公开发布或商业使用前，仍需核对生成工具适用条款；本次没有完成版权/商业许可审查。

## 未选中的Demo素材

- `desk_reflection.png`：与开篇桌前场景视觉重复，且不是AI客服生产率研究的强语义匹配；视频P07改用文章FIG-06。
- `office1.png`、`office2.png`、`stairs.png`、`mountain.png`：带有预渲染文字/图表或裁切边框，不是干净的可复用母图。

视频目标映射见 [Demo v2共享资产页映射](../project/ppt-demo-v2/shared-assets-page-map.json)。当前MP4尚未重渲染，视频仍暂停；不要把源代码更新描述为新视频已经生成。
