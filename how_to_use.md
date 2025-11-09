下面是一份**面向任务执行者新手**、能直接上手的《任务学 Excel 模板》使用教程。建议你下载我刚修过的小问题的版本（修正了高亮逻辑与隐藏列）：

* **最新版 v1.1**（推荐）：[下载 .xlsx](sandbox:/mnt/data/TaskScience_Task_Execution_Template_v1_1.xlsx)
* 旧版 v1.0（若你已在用，可继续）：[下载 .xlsx](sandbox:/mnt/data/TaskScience_Task_Execution_Template.xlsx)

---

# 一、10 分钟快速起步

1. 打开 **Config**：

* 在 **Owner 列表**填你的名字与同事名字。
* 如需自定义 **Category**（产品/市场/客服…），在其列表添加。
* 确认 **Priority & SLA**（Must/Should/Could/Won’t 的交付天数）。
* 需要的话，调整 **WIP 上限**（每人同时进行的任务数）与 **复杂度权重**（WCS）。

2. 打开 **Tasks**：
   只填**必填列**：**TaskID、Title、Owner、Status、Priority、Start Planned**（或直接填 **Due**）。

> 建议 TaskID 写成「2025-001」「OPS-023」。

3. （可选）打开 **Subtasks**：
   给大任务拆 3–7 个子任务，按列填 **TaskID、SubtaskID、Title、Done?**。

4. （可选）打开 **Dependencies**：
   如果 A 任务要等 B 任务完成，在这里增加行：「**TaskID=A，DependsOnID=B**」。

5. 看 **Dashboard** 仪表盘：
   确认 **WIP**、近 7 天**吞吐**、近 30 天**按时交付率**、**Top10（RICE/WSJF）**建议。

> 想用 RICE/WSJF 排序？在 **Tasks** 右键“**取消隐藏列 O:V**”，按教程填写。

---

# 二、各工作表逐列填写指南（新手口径）

## 1）Config（一次性设置，全表生效）

* **Status 列表**：默认 Backlog/Ready/Doing/Blocked/Review/Done/Archived。建议先别改。
* **Priority & SLA**：

  * **Priority**：Must（关键）、Should（重要）、Could（可做）、Won’t（暂不做）
  * **SLA Days**：优先级对应默认承诺天数（自动算 Due）。
  * **WIP Limit Hint**：参考每个优先级建议的同时进行数（信息提示，不强制）。
* **Category**：任务类型（产品/市场/运营…），用于筛选与统计。
* **Owner**：任务负责人的下拉来源。
* **全局参数**：

  * **DueSoon 阈值**：距离到期几天内算“临近期”。
  * **默认 WIP 上限**：超过会触发“WIP Breach?” 告警（在 Tasks 里判定）。
* **复杂度权重（WCS）**：5 项权重相加≈1。默认：

  * Uncertainty 0.25、Dependencies 0.20、Novelty 0.15、Risk 0.25、SkillGap 0.15。

## 2）Tasks（你主要工作的地方）

**必填列**

* **TaskID**：唯一标识。规则自定，保持简短可检索即可。
* **Title**：建议 “动词 + 对象 + 约束”，如「上线 LP 页面（US 区/11-25 前）」。
* **Owner**：从下拉选。没看到名字？去 Config→Owner 列表添加。
* **Status**：

  * **Backlog** 待排队，**Ready** 依赖满足可拉取，**Doing** 正在做，**Blocked** 卡住，
  * **Review** 待验收，**Done** 完成，**Archived** 归档。
* **Priority**：Must/Should/Could/Won’t。影响自动 Due 的 SLA。
* **Start Planned**（或 **Due**）：二选一最少给一个。

  * 给 **Start Planned**：系统会按 Priority 的 SLA 自动算 **Due (Auto)**，**Due**会引用它。
  * 若要手动承诺到期，直接填 **Due (Manual)**，最终 **Due**会用手动值。

**推荐填写**

* **Size**：工作量粗估（整数）。建议用斐波那契：1/2/3/5/8/13。
* **Est Hours**：预计小时数（用于效率与 RICE 的 Effort 兜底）。
* **Blocked? / Blocked Reason**：堵了就选 TRUE，并写明原因（等资源/等审批/等上游…）。
* **Actual Start / Actual End / Actual Hours**：开始/结束/实际工时。

  * **Lead/Cycle Time** 会自动计算（v1.1 简化为同一口径 = End-Start）。
  * **Flow Efficiency** = 实际工时 /（自然历时×24h），越高越好。

**复杂度 5 项（0–5 分法，按直觉打分即可）**

* **Uncertainty**：需求/信息不确定度。0=清晰 SOP；5=目标模糊/多变。
* **Dependencies**（评分）**：跨团队/系统的依赖多寡与脆弱度。0=无；5=多且脆弱。
* **Novelty**：新颖度/第一次做。0=重复性工作；5=全新路径。
* **Risk**：失败代价/曝光/安全/合规。0=低；5=高风险。
* **SkillGap**：当前能力差距。0=拿手；5=远超舒适区。
* **WCS**（自动）：按 Config 权重汇总，**>3** 就要拆解或预留缓冲。

**RICE（列 O:V 默认隐藏，想用请取消隐藏）**

* **Reach**：触达规模（期内人数/订单/团队）。
* **Impact**：影响强度（常用 0.25/0.5/1/2/3）。
* **Confidence**：把握度 0–1（如 0.6/0.8/0.9）。
* **Effort(RICE)**：投入（人时）。不写则用 **Est Hours**。
* **RICE Score**（自动）= Reach×Impact×Confidence / Effort。**分越高越先做**。

**WSJF（同在 O:V）**

* **Cost of Delay**：延迟损失（可粗估：业务价值+时效性+风险降低，1–100）。
* **Job Size**：工作量（不写则用 Size）。
* **WSJF Score**（自动）= CoD / JobSize。**分越高越先做**。

**系统列（自动）**

* **Due**：最终到期日（Manual 优先，否则用 Auto）。
* **%Complete**：如有子任务，按已勾选占比算；无子任务则 Done=100%，否则 0%。
* **Overdue?**：未完成且 Due＜今天 → 标记 **Overdue** 并整行红色高亮（v1.1 修正）。
* **Open Deps**：**Dependencies 表**中未完成的前置数。
* **Ready?**：Backlog 且未 Block 且 Open Deps=0 → **Yes**（代表可以拉取做）。
* **Owner WIP / WIP Breach?**：统计负责人正在进行数，超过 Config 的上限会标 **OverWIP**（默认隐藏，可取消隐藏查看）。

> ⚠️ 注意：**Tasks 表里的 “Dependencies” 列是复杂度评分**，不是依赖关系本身。真正的依赖关系在 **Dependencies 工作表**里声明。

## 3）Subtasks（子任务表）

* **TaskID**：父任务 ID（与 Tasks 中一致）。
* **SubtaskID**：子任务 ID（自定，如 T1-1/T1-2）。
* **Title**：子任务标题（动词+对象）。
* **Done?**：TRUE/FALSE。
* **Owner(optional)**：可空。

> 勾选子任务后，Tasks 里的 **%Complete** 会自动更新。

## 4）Dependencies（依赖表）

* **TaskID**：本任务。
* **DependsOnID**：它依赖的另一个任务。

> 例：A 依赖 B，就加一行「TaskID=A，DependsOnID=B」。当 B 的 **Status=Done**，A 的 **Open Deps** 才会减为 0，A 才会显示 **Ready?=Yes**。

## 5）Dashboard（仪表盘）

* **当前 WIP（Doing+Blocked）**：现在手上在做+卡住的总数（负荷）。
* **近 7 天吞吐**：最近 7 天标记为 Done 的数量（节拍）。
* **近 30 天按时交付率**：近 30 天内 **Actual End ≤ Due** 的 Done 任务占比。
* **近 30 天平均前置期**：Done 任务的平均（End-Start）天数。
* **状态分布柱状图**：各状态的数量。
* **近 28 天完成趋势**：每天完成量折线。
* **Top10（RICE/WSJF）**：从 **Backlog/Ready** 自动筛高分任务做排序建议。

  * 看不到数据？→ 在 Tasks 取消隐藏 **O:V** 列，并按上文填写 RICE/WSJF 字段。

---

# 三、你每天/每周只需要做的 7 件小事

**每日（5–10 分钟）**

1. 新任务只填最少字段（TaskID/Title/Owner/Status/Priority/Start或Due）。
2. 开工时填 **Actual Start**；下班前勾子任务、更新 **Blocked?** 与原因。
3. 完成时填 **Actual End** 与 **Actual Hours**（估不准也填，后期会越来越准）。
4. 看 **Overdue** 红行，优先处理或改期（Due Manual）。

**每周（30 分钟）**
5. 调整 **Config**：SLA/WIP 上限是否合理？复杂度权重需要微调吗？
6. 打开 **RICE/WSJF Top10**，从高到低补充 **Start Planned** 安排下周。
7. 看 **仪表盘趋势**，是否“吞吐稳定、按时率稳定、WIP 不超限”。

---

# 四、评分与输入的“傻瓜尺子”（照抄就能用）

**复杂度 0–5 分**

* **0**：完全标准、零不确定、无跨团队。
* **1**：小范围已知变体，单人可完成。
* **2**：信息明确，需沟通 1–2 方。
* **3**：信息部分缺失，跨 2–3 方，有回滚预案。
* **4**：高不确定、多依赖、影响较大。
* **5**：全新尝试/强合规/强曝光/失败代价高。

**RICE**

* **Impact**：0.25（极小）/0.5（较小）/1（中等）/2（明显）/3（巨大）
* **Confidence**：0.6（一般）/0.8（较高）/0.9（高）
* **Effort**：尽量用 **人小时**；不确定就用 1/2/3/5/8。

**WSJF**

* **CoD**（1–100）：

  * 业务价值（1–40）+ 时效性（1–40）+ 风险降低（1–20）。
* **Job Size**：用 **Size** 或人时的粗分档（1/2/3/5/8/13）。

---

# 五、常见坑 & 处理

* **看不到自己名字**：到 Config→Owner 添加，再回 Tasks 下拉选择。
* **RICE/WSJF 没结果**：Tasks 取消隐藏列 **O:V** 并填写字段。
* **依赖不生效**：别在 Tasks 的 “Dependencies（评分）”里填依赖；真正依赖要去 **Dependencies 表**新增行。
* **全部都 Overdue**：先检查是否误填了过去日期；其次检查系统日期/时区；或适当放宽 Config→SLA。
* **WIP 一直爆表**：降低 **Param_WIP_Limit**；或把低优先级任务改回 **Backlog/Ready**，保证“Doing ≤ 上限”。
* **Lead vs Cycle**：v1.1 用同一口径（End-Start）。需要更严谨的 Lead（从创建到完成）再加“Created 日期”列即可扩展。

---

# 六、建议的筛选视图（不改结构，直接能用）

* **今天要盯**：`Status ∈ {Doing, Blocked, Review} 或 Overdue?="Overdue"`
* **可拉取**：`Ready?="Yes" AND Priority ∈ {Must, Should}`
* **本周承诺**：`Due 在本周内`
* **卡点排查**：`Blocked?=TRUE` 按 `Blocked Reason` 分组
* **复盘**：`Status="Done" AND Actual End 在近30天`

---
