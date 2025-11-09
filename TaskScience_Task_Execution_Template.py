# %%
import xlsxwriter
from datetime import datetime, timedelta

path = "/mnt/data/TaskScience_Task_Execution_Template.xlsx"

wb = xlsxwriter.Workbook(path)

# --- Formats ---
fmt_title = wb.add_format({"bold": True, "font_size": 14})
fmt_h = wb.add_format({"bold": True, "bg_color": "#F2F2F2", "border": 1})
fmt_txt = wb.add_format({"border": 1})
fmt_date = wb.add_format({"num_format": "yyyy-mm-dd", "border": 1})
fmt_pct = wb.add_format({"num_format": "0.0%", "border": 1})
fmt_num1 = wb.add_format({"num_format": "0.0", "border": 1})
fmt_num2 = wb.add_format({"num_format": "0", "border": 1})
fmt_money = wb.add_format({"num_format": "#,##0.00", "border": 1})
fmt_note = wb.add_format({"font_color": "#666666", "text_wrap": True})
fmt_green = wb.add_format({"bg_color": "#E2F0D9"})
fmt_yellow = wb.add_format({"bg_color": "#FFF2CC"})
fmt_red = wb.add_format({"bg_color": "#F8CBAD"})
fmt_center = wb.add_format({"align": "center"})

# --- README Sheet ---
readme = wb.add_worksheet("README")
readme.set_column("A:A", 110)
readme.write("A1", "《任务学》Excel 工作模板 —— 实用·科学·方便", fmt_title)
readme.write("A3", "如何使用（5 步到位）", fmt_h)
readme.write("A4", 
             "1) 在【Config】填写：Owner、Category、优先级的SLA天数、WIP上限、复杂度权重。\n"
             "2) 在【Tasks】录入任务：必填列（TaskID、Title、Owner、Status、Priority、Start Planned 或 Due）。\n"
             "3) 如有：在【Subtasks】列出子任务；在【Dependencies】建立依赖关系（TaskID→DependsOnID）。\n"
             "4) 自动计算：WCS复杂度、RICE/WSJF评分、是否超期、WIP是否超标、依赖是否满足、完成率等。\n"
             "5) 在【Dashboard】查看 WIP、近28天吞吐、按时交付率、Top 排序建议（RICE/WSJF）。", fmt_txt)
readme.write("A8", "关键设计原则（只保留必要信息）", fmt_h)
readme.write("A9", 
             "• Minimal 必要字段 + 计算列；可选进阶列已默认隐藏，避免视觉负担。\n"
             "• 可配置：权重、SLA阈值、WIP限制均在【Config】可改。\n"
             "• 无宏：兼容企业环境；全部基于公式与数据验证，便于审计与复制。\n"
             "• 现代Excel：建议使用 Microsoft 365 / Excel 2021+（支持 LET / FILTER / XLOOKUP 等）。", fmt_note)

# --- Config Sheet ---
cfg = wb.add_worksheet("Config")
cfg.freeze_panes(1,0)
cfg.set_column("A:A", 22)
cfg.set_column("B:B", 14)
cfg.set_column("D:D", 18)
cfg.set_column("E:G", 12)
cfg.set_column("H:H", 18)
cfg.set_column("I:I", 18)
cfg.set_column("K:K", 36)
cfg.write("A1", "复杂度权重（WCS）", fmt_h)
cfg.write_row("A2", ["Factor", "Weight"], fmt_h)
wcs_rows = [
    ["Uncertainty", 0.25],
    ["Dependencies", 0.20],
    ["Novelty", 0.15],
    ["Risk", 0.25],
    ["SkillGap", 0.15],
]
for i, row in enumerate(wcs_rows, start=3):
    cfg.write_row(f"A{i}", row, fmt_txt)
# Name range for weights
wb.define_name("W_Weights", "='Config'!$B$3:$B$7")

# Status list
cfg.write("D1", "Status 列表", fmt_h)
status_list = ["Backlog","Ready","Doing","Blocked","Review","Done","Archived"]
for i, s in enumerate(status_list, start=2):
    cfg.write(f"D{i}", s, fmt_txt)
wb.define_name("List_Status", "='Config'!$D$2:$D$8")

# Priority + SLA
cfg.write("E1", "Priority & SLA", fmt_h)
cfg.write_row("E2", ["Priority","SLA Days","WIP Limit Hint"], fmt_h)
prio_rows = [
    ["Must", 3, 2],
    ["Should", 7, 3],
    ["Could", 14, 4],
    ["Won't", 999, 0],
]
for i, row in enumerate(prio_rows, start=3):
    cfg.write_row(f"E{i}", row, fmt_txt)
wb.define_name("List_Priority", "='Config'!$E$3:$E$6")
wb.define_name("Priority_SLA_Days", "='Config'!$F$3:$F$6")

# Category list
cfg.write("H1", "Category 列表（可自定义）", fmt_h)
for i, s in enumerate(["Product","Marketing","Ops","Finance","Legal","IT","Support","Other"], start=2):
    cfg.write(f"H{i}", s, fmt_txt)
wb.define_name("List_Category", "='Config'!$H$2:$H$20")

# Owner list
cfg.write("I1", "Owner 列表（输入姓名）", fmt_h)
for i in range(2, 50):
    cfg.write_blank(f"I{i}", None, fmt_txt)
wb.define_name("List_Owner", "='Config'!$I$2:$I$100")

# Other params
cfg.write("K1", "全局参数", fmt_h)
cfg.write_row("A9", ["DueSoon 阈值（天）", 3], fmt_txt)
cfg.write_row("A10", ["默认 WIP 上限（条/人）", 3], fmt_txt)
# give them named references
wb.define_name("Param_DueSoonDays", "='Config'!$B$9")
wb.define_name("Param_WIP_Limit", "='Config'!$B$10")

# --- Tasks Sheet ---
tasks = wb.add_worksheet("Tasks")
tasks.freeze_panes(1, 3)
tasks.set_column("A:A", 16)
tasks.set_column("B:B", 34)
tasks.set_column("C:C", 14)
tasks.set_column("D:D", 14)
tasks.set_column("E:E", 12)
tasks.set_column("F:F", 10)
tasks.set_column("G:G", 8)
tasks.set_column("H:H", 10)
tasks.set_column("I:M", 11)
tasks.set_column("N:N", 10)
tasks.set_column("O:V", 12)
tasks.set_column("W:AB", 12)
tasks.set_column("AC:AG", 12)
tasks.set_column("AH:AJ", 16)
tasks.set_column("AK:AL", 12)
tasks.set_column("AM:AN", 14)

# Table range
task_rows = 500
task_cols = [
    {"header": "TaskID"},
    {"header": "Title"},
    {"header": "Owner"},
    {"header": "Category"},
    {"header": "Status"},
    {"header": "Priority"},
    {"header": "Size"},
    {"header": "Est Hours"},
    {"header": "Uncertainty"},
    {"header": "Dependencies"},
    {"header": "Novelty"},
    {"header": "Risk"},
    {"header": "SkillGap"},
    {"header": "WCS", "formula": "LET(factors,CHOOSE({1,2,3,4,5},[@[Uncertainty]],[@[Dependencies]],[@[Novelty]],[@[Risk]],[@[SkillGap]]),SUMPRODUCT(W_Weights,factors))", "format": fmt_num2},
    {"header": "Reach"},
    {"header": "Impact"},
    {"header": "Confidence"},
    {"header": "Effort(RICE)"},
    {"header": "RICE Score", "formula": "IFERROR([@[Reach]]*[@[Impact]]*[@[Confidence]]/IF([@[Effort(RICE)]]=\"\",[@[Est Hours]],[@[Effort(RICE)]]),\"\")", "format": fmt_num1},
    {"header": "Cost of Delay"},
    {"header": "Job Size"},
    {"header": "WSJF Score", "formula": "IFERROR([@[Cost of Delay]]/IF([@[Job Size]]=\"\",[@[Size]],[@[Job Size]]),\"\")", "format": fmt_num1},
    {"header": "Start Planned"},
    {"header": "Due (Manual)"},
    {"header": "Due (Auto)", "formula": "IF([@[Start Planned]]=\"\",\"\",[@[Start Planned]]+XLOOKUP([@[Priority]],List_Priority,Priority_SLA_Days,7))", "format": fmt_date},
    {"header": "Due", "formula": "IF([@[Due (Manual)]]<>\"\",[@[Due (Manual)]],[@[Due (Auto)]])", "format": fmt_date},
    {"header": "Actual Start"},
    {"header": "Actual End"},
    {"header": "%Complete", "formula": "LET(total,COUNTIFS(tblSubtasks[TaskID],[@TaskID]),done,COUNTIFS(tblSubtasks[TaskID],[@TaskID],tblSubtasks[Done?],\"TRUE\"),IF(total=0,IF([@Status]=\"Done\",1,0),done/total))", "format": fmt_pct},
    {"header": "Overdue?", "formula": "IF(AND([@Status]<>\"Done\",[@Due]<>\"\",[@Due]<TODAY()),\"Overdue\",\"\")"},
    {"header": "Lead Time (days)", "formula": "IF(AND([@[Actual Start]]<>\"\",[@[Actual End]]<>\"\"),[@[Actual End]]-[@[Actual Start]],\"\")", "format": fmt_num1},
    {"header": "Cycle Time (days)", "formula": "IF(AND([@[Actual Start]]<>\"\",[@[Actual End]]<>\"\"),[@[Actual End]]-[@[Actual Start]],\"\")", "format": fmt_num1},
    {"header": "Flow Efficiency", "formula": "IFERROR([@[Actual Hours]]/(24*[@[Lead Time (days)]]),\"\")", "format": fmt_pct},
    {"header": "Actual Hours"},
    {"header": "Blocked?",},
    {"header": "Blocked Reason"},
    {"header": "Open Deps", "formula": "LET(id,[@TaskID],deps,FILTER(tblDeps[DependsOnID],tblDeps[TaskID]=id,\"\"),IF(deps=\"\",0,SUM(--(XLOOKUP(deps,tblTasks[TaskID],tblTasks[Status],\"\")<>\"Done\"))))", "format": fmt_num2},
    {"header": "Ready?", "formula": "IF(AND([@Status]=\"Backlog\",[@[Blocked?]]<>\"TRUE\",[@[Open Deps]]=0),\"Yes\",\"\")"},
    {"header": "Owner WIP", "formula": "COUNTIFS(tblTasks[Owner],[@Owner],tblTasks[Status],\"Doing\")", "format": fmt_num2},
    {"header": "WIP Breach?", "formula": "IF(AND([@Status]=\"Doing\",[@[Owner WIP]]>Param_WIP_Limit),\"OverWIP\",\"\")"},
]
tasks.add_table(0, 0, task_rows, len(task_cols)-1, {
    "name": "tblTasks",
    "columns": task_cols,
    "style": "Table Style Medium 2",
})

# Data validations
tasks.data_validation(1, 2, task_rows, 2, {"validate": "list", "source": "=List_Owner"})
tasks.data_validation(1, 3, task_rows, 3, {"validate": "list", "source": "=List_Category"})
tasks.data_validation(1, 4, task_rows, 4, {"validate": "list", "source": "=List_Status"})
tasks.data_validation(1, 5, task_rows, 5, {"validate": "list", "source": "=List_Priority"})
tasks.data_validation(1, 33, task_rows, 33, {"validate": "list", "source": "TRUE,FALSE"})

# Conditional formatting: Overdue
tasks.conditional_format(1, 0, task_rows, len(task_cols)-1, {
    "type": "formula",
    "criteria": '=$AB2="Overdue"',
    "format": fmt_red
})
# Conditional formatting: Blocked
tasks.conditional_format(1, 0, task_rows, len(task_cols)-1, {
    "type": "formula",
    "criteria": '=$AH2="TRUE"',
    "format": fmt_yellow
})
# Conditional formatting: WIP breach
tasks.conditional_format(1, 0, task_rows, len(task_cols)-1, {
    "type": "formula",
    "criteria": '=$AL2="OverWIP"',
    "format": fmt_red
})

# Hide advanced columns to keep UI clean
# Complexity inputs shown, but some derived columns hidden for simplicity
tasks.set_column("I:M", 11, None)  # keep visible (inputs)
tasks.set_column("N:N", 10, None, {"hidden": False})  # WCS visible
tasks.set_column("O:V", 11, None, {"hidden": True})   # RICE/WSJF inputs/derived (Advanced)
tasks.set_column("Y:Y", 12, fmt_date)  # Due
tasks.set_column("Z:AC", 12, None, {"hidden": True})  # Actuals/Cycle/Flow
tasks.set_column("AE:AE", 12, None, {"hidden": True})  # Actual Hours hidden
tasks.set_column("AH:AJ", 16, None, {"hidden": False})  # Blocked/OpenDeps/Ready
tasks.set_column("AK:AL", 12, None, {"hidden": True})  # Owner WIP/Breach hidden

# --- Subtasks Sheet ---
subs = wb.add_worksheet("Subtasks")
subs.freeze_panes(1, 0)
subs.set_column("A:A", 16)
subs.set_column("B:B", 14)
subs.set_column("C:C", 40)
subs.set_column("D:D", 10)
subs.set_column("E:E", 14)

subs_cols = [
    {"header": "TaskID"},
    {"header": "SubtaskID"},
    {"header": "Title"},
    {"header": "Done?"},
    {"header": "Owner(optional)"}
]
subs_rows = 1000
subs.add_table(0, 0, subs_rows, len(subs_cols)-1, {
    "name": "tblSubtasks",
    "columns": subs_cols,
    "style": "Table Style Light 9",
})
subs.data_validation(1, 3, subs_rows, 3, {"validate": "list", "source": "TRUE,FALSE"})

# --- Dependencies Sheet ---
deps = wb.add_worksheet("Dependencies")
deps.freeze_panes(1, 0)
deps.set_column("A:A", 16)
deps.set_column("B:B", 16)
deps.write("A1", "依赖声明（TaskID 依赖 DependsOnID）", fmt_h)

deps_cols = [
    {"header": "TaskID"},
    {"header": "DependsOnID"},
]
deps_rows = 1000
deps.add_table(1, 0, deps_rows, len(deps_cols)-1, {
    "name": "tblDeps",
    "columns": deps_cols,
    "style": "Table Style Light 9",
})

# --- Dashboard Sheet ---
dash = wb.add_worksheet("Dashboard")
dash.set_column("A:D", 26)
dash.set_column("F:H", 16)
dash.write("A1", "执行驾驶舱", fmt_title)

# KPIs
dash.write("A3", "当前WIP（Doing+Blocked）", fmt_h)
dash.write_formula("B3", 'COUNTIFS(tblTasks[Status],"Doing")+COUNTIFS(tblTasks[Status],"Blocked")', fmt_num2)

dash.write("A4", "近7天吞吐（Done）", fmt_h)
dash.write_formula("B4", 'COUNTIFS(tblTasks[Status],"Done",tblTasks[Actual End],">"&TODAY()-7)', fmt_num2)

dash.write("A5", "近30天按时交付率", fmt_h)
dash.write_formula("B5", 'IFERROR(COUNTIFS(tblTasks[Status],"Done",tblTasks[Actual End],">"&TODAY()-30,tblTasks[Actual End],"<="&tblTasks[Due]) / COUNTIFS(tblTasks[Status],"Done",tblTasks[Actual End],">"&TODAY()-30),"")', fmt_pct)

dash.write("A6", "近30天平均前置期（天）", fmt_h)
dash.write_formula("B6", 'IFERROR(AVERAGEIFS(tblTasks[Lead Time (days)],tblTasks[Status],"Done",tblTasks[Actual End],">"&TODAY()-30),"")', fmt_num1)

# Status breakdown (Counts)
dash.write("F2", "Status 分布", fmt_h)
dash.write_column("F3", status_list)
for i, s in enumerate(status_list, start=3):
    dash.write_formula(f"G{i}", f'COUNTIFS(tblTasks[Status],"{s}")', fmt_num2)
dash.write("H2", "说明：按当前状态统计任务数量", fmt_note)

# Chart: Status distribution (column)
chart1 = wb.add_chart({"type":"column"})
chart1.add_series({
    "name": "Status Count",
    "categories": f"=Dashboard!$F$3:$F$9",
    "values": f"=Dashboard!$G$3:$G$9",
    "data_labels": {"value": True},
})
chart1.set_title({"name": "状态分布"})
chart1.set_x_axis({"name": "Status"})
chart1.set_y_axis({"name": "Count"})
dash.insert_chart("F12", chart1, {"x_scale": 1.2, "y_scale": 1.2})

# Throughput last 28 days
dash.write("A9", "近28天吞吐（按实际完成日）", fmt_h)
# Dates
for i in range(28):
    r = 10 + i
    dash.write_datetime(r, 0, datetime.today().date() - timedelta(days=27-i), fmt_date)
    dash.write_formula(r, 1, '=COUNTIFS(tblTasks[Status],"Done",tblTasks[Actual End],"="&A{})'.format(r+1), fmt_num2)

chart2 = wb.add_chart({"type":"line"})
chart2.add_series({
    "name": "Done/Day",
    "categories": "=Dashboard!$A$11:$A$38",
    "values": "=Dashboard!$B$11:$B$38",
    "data_labels": {"value": False},
})
chart2.set_title({"name": "近28天完成趋势"})
chart2.set_x_axis({"name": "Date"})
chart2.set_y_axis({"name": "Done"})
dash.insert_chart("A12", chart2, {"x_scale": 1.4, "y_scale": 1.2})

# Top suggestions by RICE and WSJF (dynamic arrays)
dash.write("A40", "Top 10（按 RICE）", fmt_h)
dash.write_formula("A41", 'IFERROR(TAKE(SORTBY(FILTER(CHOOSECOLS(tblTasks[#All],1,2,6,19), (tblTasks[Status]="Backlog")+(tblTasks[Status]="Ready")),CHOOSECOLS(tblTasks[#All],19),-1),10), "（无数据）")')
dash.write("F40", "Top 10（按 WSJF）", fmt_h)
dash.write_formula("F41", 'IFERROR(TAKE(SORTBY(FILTER(CHOOSECOLS(tblTasks[#All],1,2,6,22), (tblTasks[Status]="Backlog")+(tblTasks[Status]="Ready")),CHOOSECOLS(tblTasks[#All],22),-1),10), "（无数据）")')

# Notes for columns picked:
dash.write("A42", "列：TaskID | Title | Priority | RICE Score", fmt_note)
dash.write("F42", "列：TaskID | Title | Priority | WSJF Score", fmt_note)

# --- Named formulas for convenience ---
wb.define_name("TasksTable", "='Tasks'!$A$1:$AN$"+str(task_rows+1))

# Close workbook
wb.close()

path
