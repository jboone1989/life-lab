# No.001 · 共享内容与视觉资产审计

日期：2026-12-16  
状态：**架构与盘点已提交；真正的跨媒介母资产复用尚未完成。** 本文件是对当前仓库与 Demo v2 的回溯审计，不代表文章或视频通过内容/视觉验收。

## 权威内容源

- 当前文章母稿：[`04-article.md`](../../04-article.md)，v2.0，Git blob SHA `2f6bdc4654e9dc3b85a8d973198585d7259ce569`。
- 当前文章章节：开篇、第一至第七节、结语。
- Demo v2 使用的母稿 SHA 与此一致，因此样片的内容起点与当前文章版本相同；但它只是约99秒、8页的部分样片，不是完整文章的视频化覆盖。
- 旧 `publish/baoyu` 包中的正文仍是 v1.8，已经过期，禁止拿它当当前文章母稿；其中图片文件仍被当前 `04-article.html` 引用，可单独检查资产，不继承旧正文。

## 当前资产盘点

### 文章

当前图文HTML/审阅版引用：

- 4幅AI情境插画：A01 crossroads、A02 study、A03 project、A04 home，位于 `episodes/001/publish/baoyu/assets/`。
- 8幅可编辑知识图SVG：FIG-01、02、04、06、08、09、10、11，位于 `episodes/001/layout/figures/`。
- 4幅艺术图源自一张2×2拼图裁切，宽度约758–764px；虽已进入文章，但仍需独立高分辨率美术审查，不能直接当作已批准的跨媒介高清母图。
- 8幅SVG是文章现有可编辑图解源，适合作为未来视频动画的优先候选；需要核对分层结构与视频阅读尺度，不得在视频代码中另抄一份数据。

### Demo v2

源ZIP：`life_lab_ppt_source_v2.zip`，SHA-256：

`95451004cd1e7758e1457e83e77ab7597d766d08eac5481988057966a46844ea`

分镜实际引用三张情境图：

| Asset ID | 页面 | 尺寸 | SHA-256 | 候选用途 |
|---|---:|---:|---|---|
| DEMO-PHOTO-HERO-REVIEW | P01 | 1672×941 | `f730f6d6842c2e9ca5113925cac5d1cbe3253a5ea812b5e28b2b46bf358e8d60` | 可评估用于文章开篇，替代或补充A01 |
| DEMO-PHOTO-COUPLE-BUDGET | P04 | 1672×941 | `87749be66e11949f22f7b02c8d55f07e842f46cd0519f796a6dc50a7e61e4719` | 可评估用于家庭责任、工作选择或支出约束段落 |
| DEMO-PHOTO-DESK-REFLECTION | P07 | 1672×941 | `c1c225ee120f774e80536770d01b685d38a3f885cea0a422491cbce4cd84d8ae` | 桌前人物情境；与AI客服生产率主题是否匹配仍需复核 |

以上三张图目前只存在于本次对话交付的ZIP附件中，没有迁移为仓库中的持久母文件。ZIP另含 office1、office2、stairs、mountain 等素材，但它们没有被 Demo v2 的正式分镜引用，不应默认加入文章或视频。

Demo v2 的数据图、资产负债图和流程元素由样片专用 `render.py` 直接绘制，并没有复用文章的8份SVG。旧 `episodes/001/assets/S01–S13.svg` 是此前视频预制作资产，也不是Demo v2的共享图源。

## 当前结论

**当前文章与Demo v2的直接共享母资产数量为0。**

它们共用同一篇文章的内容版本，但视觉资产各自独立：
- 文章：A01–A04 + 8份SVG；
- Demo v2：3张独立照片 + `render.py` 内程序绘制的图形。

因此，Demo v2只证明页面式视觉形式可接受，不能被描述成共享资产生产流程已经落地。新架构的作用是从下一轮开始避免继续产生两套资产；No.001需要先做资产迁移与选择。

## 后续执行顺序

1. 先保持当前文章母稿和已批准的Demo v2不变，不自动重写或恢复视频全片。
2. 需要继续处理No.001图文时，先确认A01–A04是否保留；优先审查Demo三张高分辨率照片是否适合替代/补充，而不是无理由再生成一套近似图。
3. 将被选中的母图迁移到可持久访问的 `episodes/001/visual-assets/masters/`，登记资产ID、来源、许可、哈希、ALT与适用内容单元。仅有ZIP附件路径不算持久资产。
4. 文章HTML、GitHub图文版、X/微信输入都引用同一母资产ID；不同平台只生成必要裁切版本。
5. 视频任务获授权恢复后，分镜引用相同资产ID；图表优先从文章SVG母稿生成视频分层/动画，不在 `render.py` 中另画一套数值。
6. 每次母稿、图表数据或母图变化后，按架构文件标记并重新生成受影响的派生输出。

机器可读盘点：
- [asset-manifest.json](asset-manifest.json)
- [content-map.json](content-map.json)

通用规则：
- [单一内容源与共享视觉资产架构](../../../../templates/content-production-architecture.md)
- [内容单元映射模板](../../../../templates/content-unit-map.template.json)
- [视觉资产清单模板](../../../../templates/visual-asset-manifest.template.json)

视频全片仍处于暂停状态。此盘点不授权公开发布、付费或账号操作。
