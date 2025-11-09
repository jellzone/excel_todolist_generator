### 你能直接用起来的点

* **Tasks**（主表）：只填你必须关心的列（TaskID、Title、Owner、Status、Priority、Start Planned 或 Due），其它指标自动算。
* **Subtasks / Dependencies**：可选。填了就会自动计算进度、依赖是否满足。
* **Dashboard**：自动给出 WIP、近 7 天吞吐、近 30 天按时交付率、完成趋势，以及**RICE/WSJF 前十**建议清单。
* **Config**：把 Owner、Category、Priority 的 SLA 天数、WIP 上限、复杂度权重改成你的口径即可。

---

### 主表（Tasks）里已内置的关键公式（都已写好）

* **WCS 复杂度**：`=SUMPRODUCT(W_Weights, {Uncertainty,Dependencies,Novelty,Risk,SkillGap})`
* **RICE**：`=(Reach*Impact*Confidence) / Effort`（若 Effort 为空自动用 Est Hours）
* **WSJF**：`=Cost of Delay / Job Size`（若 Job Size 为空自动用 Size）
* **自动 Due**：按 Priority→SLA 天数自动给出 Due（仍可手填覆盖）
* **%Complete**：来自子任务完成度

  ```
  =LET(total,COUNTIFS(tblSubtasks[TaskID],[@TaskID]),
       done, COUNTIFS(tblSubtasks[TaskID],[@TaskID],tblSubtasks[Done?],"TRUE"),
       IF(total=0, IF([@Status]="Done",1,0), done/total))
  ```
* **Overdue**：未完成且 Due < Today → “Overdue”
* **Open Deps**（依赖未完成数）：

  ```
  =LET(id,[@TaskID],
       deps, FILTER(tblDeps[DependsOnID], tblDeps[TaskID]=id, ""),
       IF(deps="",0, SUM(--(XLOOKUP(deps, tblTasks[TaskID], tblTasks[Status], "")<>"Done"))))
  ```
* **Ready?**：Backlog 且未 Block 且 Open Deps=0 → “Yes”
* **Owner WIP / WIP Breach**：按 Owner 统计 Doing 数量，对比 Config 中的 WIP 上限

> 说明：以上都是单元格公式与结构化引用，打开即算，不需要任何宏。

---

### 已做的防混乱设计

* **最小必要视图**：进阶列（RICE/WSJF细节、部分时效指标）已默认隐藏；只保留“看得懂、能决策”的列。
* **清晰的下拉与校验**：Owner、Category、Status、Priority 都是下拉选择，输入干净。
* **风险高亮**：Overdue、Blocked、WIP 超限都会整行高亮，不会漏看。
* **参数集中**：所有口径都在 Config 改一次全表生效（SLA、WIP、权重……）。

---

### 仪表盘（Dashboard）

* **WIP（Doing+Blocked）**、**近7天吞吐**、**近30天按时交付率**、**平均前置期** 直接看到。
* **近28天完成趋势** 折线图，判断节奏是否稳定。
* **Top 10（RICE/WSJF）** 自动筛出 Ready/Backlog 的高价值任务，避免瞎忙。

---

### 三个实操建议（让它真正省心）

1. **先小后全**：第一天只填你本周的 10–20 个任务，别把历史全导入。稳定后再补。
2. **强制 Start/Due**：没有开始/到期日的任务，等于“没承诺”。用下拉状态 + 日期把承诺显性化。
3. **周更 Config**：每周例会同步一次 SLA / WIP 上限 / 权重，避免指标被“博弈”。
