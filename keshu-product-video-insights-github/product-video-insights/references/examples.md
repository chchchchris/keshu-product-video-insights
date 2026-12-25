# Hypothetical examples for calibration

All products, locators, events, quotations and outcomes here are fictional. Do not transfer them to a real report.

## Example inputs

- “科叔帮你做视频分析”（附产品使用视频）
- “科叔帮你做视频分析，看看这段咖啡机评测里，哪些操作和评测者的说法不一致。”
- “$product-video-insights Compare the two stick vacuum recordings. Which parts of emptying the bin create extra work, and what could we prototype?”
- “请分析这段吹风机使用视频。重点看换手、后脑勺吹干和收纳，区分实际动作和用户的评价。”
- “We have only a description of a new smart ring. Plan how to observe charging and removal.”
- “这是一份没有时间码的咖啡机评测逐字稿。只根据原话分析，有哪些线索值得补拍？”

## Hypothetical worked report in Simplified Chinese

### 1. 执行摘要

一次冲泡用到了两个杯子。评测者先尝试放入随行杯，再换小杯接咖啡，最后倒回随行杯。优先验证一个方向，让准备出门的人能直接用常带的杯子接咖啡。片段只支持这一种杯型在当前设置下的困难。

### 2. 产品和视频概况

| 项目 | 说明 |
|---|---|
| 产品名称 | 台式咖啡机 |
| 品牌与型号 | 未提供 |
| 产品类别 | 厨房小家电 |
| 核心功能 | 将咖啡注入容器 |
| 视频来源 | V01 · 假设素材 mug-demo.mp4 |
| 视频时长 | 00:00:36 |
| 分析范围 | 00:00:04–00:00:28，连续画面及同期声，完成四轮观察 |
| 使用者 | P01，评测者，使用经验未知 |
| 使用环境 | 厨房台面，可见两只杯子 |
| 视频类型 | 单人演示，是否赞助未知 |
| 研究限制 | 看不到面部、底座调节机构和后续清洗，未提供说明书 |

### 3. 九维行为分析

下表均指 V01 已查看的片段。O01 只计一次。

| 维度 | 证据状态 | 时间 | 可观察行为 | 用户陈述 | 可能的设计启示 |
|---|---|---|---|---|---|
| Workaround — 替代行为 | Observed and Reported | 00:00:06–00:00:26 | O01 换杯后转倒 | 见 O01 原话 | 核查杯高兼容性 |
| Hesitation — 犹豫行为 | Not Observed | 片段内 | 选择杯子时未见试探性停顿 | 无相关陈述 | 暂无 |
| Overhead — 隐形工作 | Observed | 00:00:22–00:00:26 | O01 多用一个杯子转倒 | 未提到清洗 | 关注额外容器 |
| Repetition — 重复行为 | Not Observed | 片段内 | 可见的一次冲泡没有重复指令 | 无相关陈述 | 暂无 |
| Troubleshooting — 故障修复 | Not Observed | 片段内 | 没有可见的诊断或重启 | 无相关陈述 | 暂无 |
| Repurposing — 意外使用 | Not Observed | 片段内 | 仍以接咖啡为目标 | 无相关陈述 | 暂无 |
| Compensation — 身体补偿 | Insufficient Evidence | 片段内 | 镜头只拍到杯子和手部局部 | 无相关陈述 | 补拍上身和双手 |
| Avoidance — 回避行为 | Insufficient Evidence | 片段内 | 无法判断是否放弃使用某项功能 | 缺少选项及动机信息 | 追问其他接取方式 |
| Affect — 情绪外露 | Insufficient Evidence | 片段内 | 面部不入镜，语气难辨 | 未明确评价感受 | 保留未知 |

**O01 · V01 · 00:00:06–00:00:26 · 接取和转倒**

- 观察到随行杯上沿碰到出液口。P01 换用矮杯，冲泡结束后把咖啡倒进随行杯。结果是随行杯装入咖啡，矮杯也接触过咖啡。未拍到洗杯。
- P01 在 00:00:09 说 “I use the little cup first because this one doesn't fit.” 译文为“我先用小杯子，因为这个放不下。”
- 两个标签共用 O01。可能与出液口下方净空有关，也可能是托盘高度可调但未调整。动作和原话清楚，对单次事件把握高。对原因的把握中等，需检查机构和说明书。

### 4. 关键行为洞察

**I01 · 用户想把咖啡装进出门要带的杯子。** O01 的替代行为和隐形工作同时指向同一件事。机器出液时，用户的任务还没结束。如果只测冲泡时长，就会漏掉转倒。需要验证的需求是一次接取即可带走。先确认现有调节方式，再决定是否改结构。

### 5. 优先产品方向

现有材料支持一项原型验证。其余维度未提供独立的改进依据。

| 优先级 | 方向 | 核心需求 | 证据强度 | 用户影响 | 可行性 | 创新潜力 |
|---|---|---|---|---|---|---|
| 1 | 直接用随行杯接取 · I01 | 少转倒一次 | 中等，单个有原话的事件 | 有望少用一个容器 | 需核查底座空间 | 同一承托面兼顾高矮杯 |

#### 方向 1 — 让随行杯直接接取咖啡

- **A. 行为证据**　V01 · O01 · 00:00:06–00:00:26。换矮杯再转倒，原话见 O01。
- **B. 核心问题**　杯沿与出液口在当前设置下发生干涉，尚不清楚能否调整。
- **C. 用户洞察**　出门前，咖啡到达要带走的容器才算完成任务。
- **D. How Might We**　怎样让人直接用常带的杯子接取咖啡，同时保留矮杯接取时的稳定性？
- **E. 产品概念**　先查现有调节结构。若确实缺少净空，试做双高度承托台。矮杯放在上层，翻起上层后随行杯放在下层。备选方案是升降出液口，需要另查活动管路和密封。
- **F. 预期用户价值**　希望减少转倒和额外容器，降低出门前担心洒出的可能。情绪收益仍需确认。
- **G. 创新价值**　把改变杯高的动作放在承托面，保留同一个出液位置。对比基准是 O01 的现有操作。
- **H. 实施考虑**　核查底部净空、锁止、承重、防倾倒、夹手、积液和清洗死角。铰链可能增加模具、装配和耐久测试成本。
- **I. 验证计划**　让常带不同杯型的人交替使用原机与等比例样机，平衡试用顺序，先用冷水。记录无需转倒的完成次数占尝试次数的比例、每次接取用时及洒出量。若直装率提高且矮杯稳定性与洒出量未变差，再做工程验证。若原机调节后即可完成，优先测试提示是否好找。
- **J. 推荐理由**　该方案直接检验净空假设，可先用静态模型测试。若底座无法容纳高杯，重新比较升降出液口的代价。

### 6. 研究限制与下一步

单人、单杯型演示不能说明问题有多普遍。先检查托盘和说明书，再拍摄不同杯型、熟练程度与完整清洗过程。最有区分力的问题是“你上次用这个杯子接咖啡时，从头到尾是怎么做的？”

## Short calibration cases

| Hypothetical input | Appropriate response |
|---|---|
| Only a ring description | Plan to observe removal, alignment, charge confirmation and retrieval. Capture hand and dock together, the indicator and audio. Compare first and familiar use. Ask “What tells you it is charging?” Request a clip before making findings. |
| Several retries, then an unrelated spill and wipe | Log retries as one episode and cleanup as another. Check whether multiple inputs are required. Preserve the unknown source of the spill. |
| A smooth filmed start | Repetition can be Not Observed for that start. Unfilmed maintenance remains Insufficient Evidence. Zero priorities is acceptable. |
| Muted hair dryer clip | Log visible hand changes. Check whether the person is changing sides. No speech, fatigue or discomfort claims without support. |
| Private video URL | “I could access the listing but not the footage. Please upload the clip or share a playable alternative.” Do not infer tasks from the title. |
| Transcript paragraph 2 says “I stopped using the steam wand because of cleanup.” | Avoidance and reported cleaning effort share a Reported by User record. Cite paragraph 2. Visual behavior and elapsed cleaning time are unknown. |
| “One press” with two button contacts onscreen | Repetition is Observed. Retain the conflicting words separately. Check for staging, a double-action control or a cut before proposing a cause. |
| Two clips show retries, a third shows one press | Match model, mode and starting state. Check whether two clips repeat the same footage. Retain the single-press case and compare conditions. |
| A documented cup rail props up a recipe card | Consider Repurposing. Check whether instructions document this use. Explore hands-free reference away from heat or vents. The action alone cannot establish delight or safety. |
| One credible need and three cosmetic variants | Rank one direction at most. Compare mechanisms under it and say what new evidence would justify another priority. |
