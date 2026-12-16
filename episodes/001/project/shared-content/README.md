# No.001 · 共享内容与视觉资产审计

日期：2026-12-16  
状态：**文章端共享母资产已落地，视频源码已完成共享映射；现有MP4尚未重渲染，成片级复用未完成。** 本文件记录源文件状态，不代表文章或视频通过最终内容/视觉验收。

## 权威内容源

- 当前文章母稿：[`04-article.md`](../../04-article.md)，v2.0，Git blob SHA `2f6bdc4654e9dc3b85a8d973198585d7259ce569`。
- 当前文章章节：开篇、第一至第七节、结语。
- Demo v2 使用的母稿 SHA 与此一致，因此样片的内容起点与当前文章版本相同；但它只是约99秒、8页的部分样片，不是完整文章的视频化覆盖。
- 旧 `publish/baoyu` 包中的正文仍是 v1.8，已经过期，禁止拿它当当前文章母稿；其中A02–A04三幅插画仍被当前 `04-article.html` 引用，旧A01已退出当前图文版。

## 当前资产盘点（R23更新）

### 已经持久化的共享母资产

- `IMG-001-01-HERO-REVIEW`：1672×941 WebP，已进入 `episodes/001/visual-assets/masters/`，文章开篇使用；视频目标页P01。
- `IMG-001-02-COUPLE-BUDGET`：1672×941 WebP，已进入同一目录，文章第二节使用；视频目标页P04。
- 两张图均由Demo v2源归档中的原始生成PNG规范化而来。母图SHA-256、原PNG SHA-256、尺寸、格式、来源成员及许可状态见 [canonical manifest](../../visual-assets/manifest.json)。
- 新增 [FIG-12](../../layout/figures/fig-12.svg)，文章用它展示相同收入、不同必要支出形成的累计储蓄差额；视频P02直接引用该SVG。
- 视频目标页还映射文章原有FIG-08、FIG-09、FIG-06、FIG-11，分别用于P03、P06、P07、P08。它们不再在视频渲染代码中另手工录入一份数据。

### 文章图文更新

- 当前文章母稿 `04-article.md` 仍为v2.0，SHA保持 `2f6bdc4654e9dc3b85a8d973198585d7259ce569`；本轮没有修改正文事实或论证。
- `04-article.html` 和 `04-article-preview.md` 已改用两张共享WebP母图，并增加FIG-12。当前HTML为14幅图像：5幅情境图（两张共享照片+三张旧插画）和9幅知识图。
- 原A01分岔道路插画保留在仓库，但已退出当前图文版；A02–A04仍保留使用。当前是No.001的混合视觉过渡版，不宣称这是永久品牌美术规范。

### 视频源级更新与未完成项

- 新的 [source renderer](../ppt-demo-v2/source/render.py) 已提交，直接读取[页面映射](../ppt-demo-v2/shared-assets-page-map.json)和canonical manifest；渲染前校验文章/content-map Git blob SHA、资产Git blob SHA及已登记SHA-256，不在Python代码中重复维护资产路径。它读取同一组WebP母资产和文章SVG母源。
- 原 `life_lab_ppt_demo_v2.mp4` 尚未重渲染。它仍使用归档内原始PNG和独立手绘图表；因此**当前已完成的是文章落地与视频源码映射，不是新视频成片级复用**。
- 视频仍暂停，本轮没有执行renderer。重新渲染、正式配音、独立内容/视觉审查、整片观看和发布仍未完成。
- `desk_reflection.png` 未选中：与开篇桌前场景重复，且弱匹配AI客服产出研究；P07改用FIG-06。office1/office2/stairs/mountain含预渲染文字或裁切边框，也未作为母资产。

机器可读文件：
- [canonical visual manifest](../../visual-assets/manifest.json)
- [content map](content-map.json)
- [audit pointer](asset-manifest.json)
- [visual asset library README](../../visual-assets/README.md)
- [Demo v2 shared-asset page map](../ppt-demo-v2/shared-assets-page-map.json)

