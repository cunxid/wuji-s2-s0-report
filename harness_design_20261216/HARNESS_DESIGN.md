# S2 / S0 harness：先编排，冻结后执行

## 2026-12-19 · 经验架构与当前 tracking 结果

**完整经验留在磁盘。** S2 的上下文只接收当前任务、公开几何、技能契约、简短经验指导和工具评分结果。数值代码加载模型权重；训练与审计程序读取历史证据。操作者按需查看报告，与新 planner 可见历史分开。

执行路径：当前几何 → 生成新 paired wrist/object 候选 → 经验 API 评分 → 选择并冻结 → 固定 S0 执行一次 → 测量全部 750 个计分行。

学习路径：将实测成功、失败及明确未知追加到账本 → 构造合格特征/标签 → 拟合版本化模型 → 冻结下一版及配对基线 → 用实际 S0 tracking 验证。反馈用于下一次开发；不在同次执行中重新选轨迹，也不拼接旧成功记录。

| 位置 | 当前内容与规模 | 谁读取 |
| --- | --- | --- |
| LLM 上下文 | 当前任务、简短指导、候选评分/选择 | S2 planner；操作者另按需查看摘要 |
| 数值进程 | 3,836,770 bytes（3.84 MB）的 MLP7592 权重 | 评分代码；完整权重不插入 prompt |
| 封存证据包 | 424,767,893 bytes（约 425 MB）；22,952 条历史账本记录 | 训练与审计程序 |
| 当前训练经验 | 12,092 条合格观测，8,740 pass / 3,352 fail，1,765 个内容/几何/runtime 组 | 746 个特征与 24 个阶段目标用于拟合 |

主 JSONL 账本约 79 MB，包含在 425 MB 归档内。归档大小不含全部原始视频/轨迹或全部训练目录。3.84 MB 仅为 MLP 成员，最佳锁定方法还包含 temporal 模型。

**最佳冻结方法：131/150 = 87.33%，同次配对 constructor 基线 99/150 = 66%，差值 +21.33 个百分点。** 两套测量一致。扩池 MLP7592_291 的开发结果是 90/100；它的后续 150 候选/150 控制锁定测试已封存但未执行。90% 尚未独立验证。最新 12,092 观测模型完成拟合和软件/数值审查，尚无物理改善结果。

通过要求所有 750 个非初始行的位置误差 ≤50 mm、姿态误差 ≤45° 并到达 reference end。50 个已知案例/42 个资产与共用 seed42 的重复执行，不是 150 个独立未见任务。tracking、取得物体、保持接触和家务完成分开。增加经验量本身不保证提高成绩。

[交互式架构](index.html#experience-architecture) · [数据与来源](experience_architecture_20261219.json) · [完整收尾](TRACKING_CLOSEOUT_20261219.md)

---

以下保留 **2026-12-16 的历史设计和任务批次快照**。其旧预算与当时结果不是 12/19 的当前状态。

**2026-12-16 · 当前实现与约定设计。** 普通技能提前在开发阶段练好；新任务只执行一次。S2 先决定整件事的顺序，只为选中的 S0 片段生成参考轨迹。全部工具调用、参考和检查条件冻结后，才开始执行。本页记录设计、当前实现边界与今晚执行计划；实际运行进度单独记录。

今晚计划：[2026-12-16 Overnight plan](#overnight-20261216)。

最新审查：[项目对照、模型现状、纸面推演与吞吐量](#review)。近成功采用“暂计通过 · 待主人审核”；实际物理标签保持独立。

## 2026-12-16 · Overnight plan {#overnight-20261216}

**当前状态：本轮已启动 50 / 50 个任务；实际动作涉及 14 个，确认通过 0，暂计通过 0；S0 已接纳 1 次入口、交接 17 ticks，参考执行 0 行。50 项关闭、0 项进行中、0 项排队；已关闭任务中 36 项在动作前停止。** 关闭不等于通过。

**预算快照（采集 2026-12-16T10:29:56.719153+00:00；账本更新时间 2026-12-16T10:20:01.425554+00:00）：** 50 项中 50 项已关闭、0 项进行中、0 项排队。关闭不等于通过。 [下载完整预算与首试 / 最佳结果清单](task_budget.json)。



### 共享修复 / 无新增物理执行 {#postround-shared-fixes}

**10:28 UTC 轮后更新：只修复公共接口说明，新增 native episodes / 任务通过均为 0。** [回执](postround_shared_receipt.json)记录 `contracts.py` 抽出已有的 typed attribute / mapping 访问规则，`controller_policy.py` 在生产 hybrid reference 中复用；423 项 focused tests 通过。没有新增 Pose 类型、运行转换，也没有改变抓取、控制器或接触行为。[接口审计](postround_interface_audit.md)保留范围与过程中的意外 legacy registry 文本暴露披露，相关内容未用于补丁或 planner 建议。

[当前软件 pins](postround_software_pins.json)与[本轮末次执行 pins](runtime_pins.json)分开：31 项边界身份中仅上述 2 个源文件变化。旧运行、首试、视频与结果仍属于各自历史版本；本次修复没有物理资格。[普通动作审计](postround_actuation_audit.md)未找到通用捕获补丁；[独立几何审计](postround_contact_zone_audit.md)确认 ±70 mm 区域是空间接触许可，未覆盖全部手指扫掠不等于已证明正确性 bug。扩张许可可能放行无关障碍接触，因此接触区域和 5 mm 净空保持不变。

[本轮学习摘要](bounded_round_learning.json)分开普通捕获 / 几何、接口 / 冻结问题；S0 经验结果与新 F 标签仍为 0。10:13 的粗粒度建议确实供 t02 使用，未产生通过的抓取。[最终独立审计](final_independent_audit.md)及[原始回执](final_independent_audit.json)未发现结果保存或计时范围内的阻塞问题；9 个早期时钟仍是估计，16 个首次结果绑定缺口明确保留。

**待主人授权的下一步：**[独立 30 分钟普通抓取开发批次](postround_next_action.md)，通用夹具、最多 2 次 native episodes（基线与一个另标替代），测量取得物体、保持与释放。当前未启动；不重开任何已关闭任务预算，不授予未执行的 S0 / F 标签。

**本轮没有实现 50 / 50。** 关闭表示本次有界开发结束，不能代替任务成功；只读规划、IK 或准备拒绝也不证明物理任务不可能。历史主人接受记录单列，不计入今晚新增通过。

[最终释放回执](final_round_release_receipt.json)记录 10:20:01 UTC 全部关闭、共享仿真锁可用、31 项 runtime pins 未变；这是退出检查，不是持续资源峰值或物理资格证明。

**每任务从首次规划累计最多 30 分钟。** 换 agent、修复、排队或重启均不续时；保存首试、最佳、原视频及剩余差距后推进。上限 **2 个 native 槽位 / 4 个 agents**，至少 14 GiB 可用 RAM；完整任务启动要求 28 GiB 空闲 GPU（含 4 GiB 余量），磁盘启动 / 运行停止门槛分别为 3072 / 1024 MiB。资源不足就排队，双 S0 策略内存峰值尚未验证。

| 最新项 | 实际结果与证据 | 剩余差距 / 处理 |
| --- | --- | --- |
| t37 美工刀 | [首次静态拒绝与最佳原视频](t37.html)：走廊修复后实际 357 ticks，普通抓取失败。 | 未形成保持抓取；S0 与切割效果未到达。开发修复与 0-tick 首试分别保留。 |
| t43 粉笔画线 | [首试 367 ticks 与侧面修复 373 ticks](t43.html)：两次均未建立可靠持物；修复后粉笔落向地面。 | 请求的画线效果均为零；首试保留为并列最佳代表，更多 ticks 不等于更好完成。两段原视频均保留。 |
| t14 拆灯泡 | [最佳实际进展与原视频](t14.html)：251 ticks = 234 ordinary + 17 交接。支撑状态抓持 held=yes、入口接纳，随后 travel guard 在参考第 0 行前停止；原始首试 0 ticks 另存。 | [关闭记录](t14_closeout.json)：未旋出、拔离、搬运或放置。1 次 S0 入口与 0 行参考执行分列；参考可跟踪性未知，S0 / F 标签为空，不计通过。 |
| 保留实际证据 | [t47](t47.html)、[t34](t34.html)、[t45](t45.html)、[t42](t42.html)、[t10](t10.html)、[t18](t18.html)、[t35](t35.html)、[t17](t17.html)、[t22](t22.html)、[t27](t27.html)、[t49](t49.html)的首试、最佳及原始视频保持原样。t34 辅助相机仍单列为同一记录动作、0 物理步。 | **关闭不等于通过。每任务累计最多 30 分钟；更换 planner、修复或基础设施恢复均不续时。** 历史主人接受记录不变；上一轮 [t44 关闭记录](t44_closeout.json)继续保留。 |

### 全部 50 项：首试、最佳与剩余差距 {#task-result-board}

每项都有独立页面；最佳由公开任务效果选定，动作更多不自动更好。未发生物理动作的条目明确列为“无动作”，不伪造视频。历史主人接受记录单独保留，不计入本轮通过数。[下载本轮账本投影](task_result_board.json)。

| 任务 / 详情 | 当前状态 | 首试 | 最佳公开结果 / 原视频 |
| --- | --- | --- | --- |
| [t01_hammer_nail](t01.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t02_crack_walnut](t02.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t03_paint_lid_shut](t03.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t04_pull_nail](t04.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t05_hang_hammer](t05.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t06_hinge_screw](t06.html) | 已关闭；未完成 | 未执行计划 / fixture；无物理动作 | 未执行计划 / fixture；无物理动作；无动作视频 |
| [t07_battery_cover](t07.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t08_pry_paint_lid](t08.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t09_valve_key](t09.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t10_mist_plant](t10.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 实际动作 368 ticks；未完成 · [原视频](t10_repair_actual.mp4) |
| [t11_spray_mirror](t11.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t12_bulb_table_lamp](t12.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t13_bulb_vanity](t13.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t14_bulb_remove](t14.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 实际动作 251 ticks；未完成 · [原视频](t14_repair_actual.mp4) |
| [t15_bulb_pendant](t15.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t16_block_tower](t16.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t17_shape_sorter](t17.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 实际动作 351 ticks；未完成 · [原视频](t17_repair_actual.mp4) |
| [t18_hob_knob](t18.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 实际动作 371 ticks；未完成 · [原视频](t18_repair_actual.mp4) |
| [t19_jar_drawer](t19.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t20_sink_plug](t20.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t21_calendar_cube](t21.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t22_seal_stamp](t22.html) | 已关闭；未完成 | 实际动作 360 ticks；未完成 | 实际动作 360 ticks；未完成 · [原视频](t22_actual.mp4) |
| [t23_milk_microwave](t23.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t24_salt_shaker](t24.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t25_fish_food](t25.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t26_can_rack](t26.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t27_paperweight](t27.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 实际动作 421 ticks；未完成 · [原视频](t27_actual.mp4) |
| [t28_can_bin](t28.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t29_lighter_candle](t29.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t30_toggle_clamp](t30.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t31_tube_lamp](t31.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t32_umbrella_stand](t32.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t33_candle_holder](t33.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t34_crush_crackers](t34.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 实际动作 340 ticks；未完成 · [原视频](t34_recovery_actual.mp4) |
| [t35_flashlight](t35.html) | 已关闭；未完成 | 实际动作 356 ticks；未完成 | 实际动作 356 ticks；未完成 · [原视频](t35_actual.mp4) |
| [t36_thermos_pour](t36.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t37_box_cutter](t37.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 实际动作 357 ticks；未完成 · [原视频](t37_board_best_actual.mp4) |
| [t38_tv_remote](t38.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t39_whiteboard_erase](t39.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t40_scrape_crumbs](t40.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t41_power_strip](t41.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t42_dish_soap](t42.html) | 已关闭；未完成 | 实际动作 383 ticks；未完成 | 实际动作 383 ticks；未完成 · [原视频](t42_actual.mp4) |
| [t43_chalk_line](t43.html) | 已关闭；未完成 | 实际动作 367 ticks；未完成 | 实际动作 367 ticks；未完成 · [原视频](t43_board_first_actual.mp4) |
| [t44_crush_garlic](t44.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |
| [t45_pepper_mill](t45.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 实际动作 385 ticks；未完成 · [原视频](t45_repair_actual.mp4) |
| [t46_table_leg](t46.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t47_level_shelf](t47.html) | 已关闭；未完成 | 实际动作 347 ticks；未完成 | 实际动作 347 ticks；未完成 · [原视频](t47_actual.mp4) |
| [t48_wheel_chock](t48.html) | 已关闭；未完成 | 首试未单独绑定 | 无物理动作；实际任务效果为零；无动作视频 |
| [t49_weigh_orange](t49.html) | 已关闭；未完成 | 实际动作 417 ticks；未完成 | 实际动作 417 ticks；未完成 · [原视频](t49_actual.mp4) |
| [t50_toy_bowling](t50.html) | 已关闭；未完成 | 无物理动作；实际任务效果为零 | 无物理动作；实际任务效果为零；无动作视频 |


**共享入口行程修复：**[应用回执](entry_alignment_application.json)与[独立复核](entry_alignment_review.json)记录 100 项测试、24 项独立检查通过。已接纳入口到首个实际命令掌心的对齐距离由精确 FK 计算，在运行副本中一次计入；冻结 payload、连续行程累计、扭矩基线、阈值、物理与 checkpoint 不变。只有 host 的 1 项边界源码改变，另外 30 项不变；[本轮末次执行 pins](runtime_pins.json)与[t14 等此前运行 pins](contact_plane_runtime_pins.json)分开。**修复后尚无原生物理资格；t14 没有重跑。**

**传给下一任务的普通规划建议：**[09:49 的三条粗粒度建议](ordinary_planning_guidance_0949.json)已提供给 t29 / t31 新 planner：安装状态轴向抓持、完整参考走廊、普通 / 入口交接 / 参考结果分开。它不含重放路径，不宣称通用抓取或 S0 可跟踪性资格；单次安装状态证据不能推广为自由拾取成功。

**输入边界披露：**操作员误允许原 t44 / t47 planner 查看 raw conditional-failure 输出，两者看到精确 source-grasp 来源后停止，未冻结完整程序或开始物理动作；已换新 planner，从独立 fresh 目录重新选择，仍共用 **09:07:11 → 09:37:11 UTC** 原始时钟。[披露摘要与原始记录 SHA-256](planner_input_boundary.json)保留这次暴露，不宣称原 planner 保持盲测。此后只提供[109 项严格字段投影](planner_capability_guidance.json)及[验证](planner_capability_guidance_validation.json)，不含 recording、source_recipe 或原始 failure 字段；这是输入整理，新增测量与经验准入均为 0。另一个几何绑定审计曾意外打印 scene XML 的自定义判定内容，未传给 planner；本页不复制其值。

**当前几何绑定范围：**[t44 离线校验](t44_loader_validation.json)保留 3 个当前部件；[t47 校验](t47_loader_validation.json)覆盖目标 root 85 的 15 个部件。root 86 的独立视觉部件虽焊接相连，仍属另一个 root，不能默认为目标 85 的几何。这些离线回执本身不授予原生 root 身份或物理资格，绑定不构成抓取或 S0 成功。

**操作员抓取复核：**[新审计](ordinary_capture_root_review.md)及[测量](ordinary_capture_root_review_evidence.json)显示目标表面可达，闭合期间相对掌心向腕部移动约 26–40 mm；t45 最大掌心误差仅 2.1 mm，仍未保持抓取。表面接近与伺服负载不能证明受力对抗或力闭合；现有证据不支持统一改 gap、姿态、夹力或坐标的行为补丁。未改运行源码、重开任务或增加 S0 标签；该审计未产生行为修复；随后入口行程修复另列于上方。

<details><summary>保留的存储恢复与接触平面修复</summary>

**存储事件与恢复：**[操作员事件回执](storage_incident_receipt.json)记录 ENOSPC 后清理 30 个 pip 下载缓存文件和两个干净、已推送的临时报表 worktree，释放约 4.0 GiB；对应提交保留，未删除数据集、检查点或原始结果，未终止他人进程。[t34 恢复回执](t34_storage_recovery_receipt.json)保存原始部分产物、未改变的冻结身份及启动器 6 项边界自检。新增磁盘保护要求启动前至少 3072 MiB 空闲，运行中低于 1024 MiB 安全停止所属任务。存储恢复本身未改 31 项边界源码、任务预算、接触 / 物理门槛或结果口径。

**共享接触平面修复：**[验证回执](contact_plane_fix_validation_receipt.json)与[独立复核](contact_plane_fix_review.json)记录 73 项软件检查通过（含 9 项平面边界用例，原实现的回归检查失败）。S0 准备将未选平面按半空间检查；原首试的 part 311 重叠仍拒绝，已冻结的抬高 2 mm 修复通过隔离及完整准备，随后实际普通抓取失败；未知形状继续拒绝。未改变 checkpoint、物理参数或净空门槛，也未授予物理资格。31 项边界源码中仅 `s0_interval.py` 改变；[此前 GT-world pin](gt_world_runtime_pins.json)与[当时 contact-plane pin](contact_plane_runtime_pins.json)分开保存。

</details>

**新绑定与静态范围：**[t42 身份绑定](t42_loader_loader_binding.json)和[t25 身份绑定](t25_loader_loader_binding.json)保留当前精确几何与 loader 路由；[t42 校验](t42_loader_validation.json) / [t25 校验](t25_loader_validation.json)分别拒绝 14 / 23 个身份负对照。它们未读取或重放 clip 动作，离线通过不授予物理资格；绑定对应的历史运行身份保留；当前源码 pin 的独立更新见下方平面修复。

**操作员只读审计，不作 planner 输入：**[ordinary → S0 审计](ordinary_s0_entry_audit.md)未发现因果身份映射错误；[末 tick 接触摘录](ordinary_s0_entry_contact_excerpt.json)显示 t10 / t17 同时接触上游腕部附件，支持外部支撑导致 retention 拒绝的假设。摘录跨该 tick 子步聚合，缺少准确 gate 瞬时快照，不能证明当时的接触数或唯一原因；pose 偏差独立阻止入口。[预姿态审计](preshape_transition_audit.md)及[公开证据](preshape_transition_evidence.json)确认 t41 检查的是请求的 cup，而不是旧 open 手姿；诊断名称有误导性，碰撞拒绝本身未被推翻。两项审计均无源码修复、门槛放宽或新增 S0 资格。

<details><summary>保留的渲染、几何与资源边界</summary>

**渲染回退边界：**[分割审计](t10_gpu_segmentation_audit.json)未确定 GPU 无效像素的根因，也没有修复生产源码。简单合成场景未重现，因此不把抗锯齿等猜测写成修复。[CPU 回退回执](cpu_render_fallback_receipt.json)仅更换渲染后端；GPU 策略推理、冻结程序 / 参考、检查点与资源门槛保持原样。后续几何修复单独计为开发，不回填首试。

**几何身份与只读证据：**[t10](t10_schema4_loader_binding_receipt.json) / [t08](t08_schema4_loader_binding_receipt.json) schema 4 绑定分别通过 78 / 102 个身份负对照；[t10 绑定](t10_loader_binding.json)明确通用圆柱 loader 不匹配喷壶，使用当前完整形状；[t08 绑定](t08_loader_binding.json)保留不同三角划分的披露。它们是离线绑定检查，不授予物理资格。[t10 / t23 只读规划回执](t10_t23_readonly_planning_receipt.json)的所有候选均为 0 ticks，名义接受不等于捕获成功。

**最新共享 GT 碰撞场景：**[修复回执](gt_collision_world_repair_receipt.json)记录 315 项合成夹具测试通过。新 host 必须明确当前几何完整，规划器才采用**每个部件的保守世界轴包围盒与平面半空间**；部件之间的间隙可保留，单个部件内部空腔仍可能被填满，不是精确 mesh 碰撞。t10 / t23 的 0-tick 回执验证了该路径实际接通，未验证物理任务效果。

不支持的形状（含 hfield）、完整性或适用性未知、持物请求、接触云身份不匹配时，保留原 RGB-D 场景并记录回退原因。平面列可能保守合并以限制障碍数，超过总体界限也回退。净空和接触许可未改变；实际可见性仍与完整几何分开。[中立机制 v4](public_execution_mechanics_v4.md)与[本轮执行源码快照](runtime_pins.json)记录范围。

**完整任务 GPU 准入：**[回执](full_task_gpu_admission.json)规定每次 full-task 启动前至少 **28 GiB 空闲显存**（两个 12 GiB 保守估计 + 4 GiB 余量）；最多两个槽位和 14 GiB 可用 RAM 规则继续生效。这可能让加载策略的任务串行；只读 CPU 采集使用原有单独门槛，双策略峰值仍未验证。

</details>

<details><summary>保留的抓取审计与机制边界</summary>

[预姿态修复回执](grasp_preshape_correction.json)保留 80 项软件检查；端点使用请求姿态，完整起始与转换检查不变，捕获资格仍未证明。此前版本恢复接触准备的头部相机观察，并从精确发送的 IK 路径计算 guard travel；t18 只验证了完整准备通过，未执行 S0 控制器。[中立执行机制补充](public_execution_mechanics_v3.md)保留。

[t35 审计](t35_audit.md)及[回执](t35_audit_receipt.json)未证明轴向、gap 或映射错误；其腕跟踪误差不能全归因于物体滑动。普通抓取不支持掌心承托，更小 gap 不授予接触权限，也没有行为修复或技能准入结论。[中立放置 / 接触契约](public_grasp_placement_contract_v1.md)、[此前共享审计](ordinary_capture_audit.md)和[回执](ordinary_capture_audit_receipt.json)继续保留。

</details>

**证据口径：**首试、最佳任务效果和执行最远分别保留。原始视频与 SHA-256 不覆盖；普通动作、入口交接与参考执行分列，未执行参考行不生成参考结果 / F 标签，近完成仍须单列“暂计通过 · 待主人审核”。历史只读拒绝见预算与旧 closeout；t21 的[输入披露](t21_planning_manifest.json)继续保留：它曾在请求冻结后读取一个含历史精确 pose / 路径的 recipe 行，不宣称未接触精确参考来源。

### 主人追加执行规则：每任务最多 30 分钟 {#task-budget-20261216}

**本节是当前 overnight goal 的执行约定补充，自 2026-12-16 起生效。** 从第一次规划起累计最多 **30 分钟真实经过时间**，包含排队、预览、修复与执行；换标签、agent 或重启不续时。预计无法在剩余预算内结束并保存结果的工作不启动。到期或已成功就保存、学习并转下一项；规则前的起点采用最早留存文件减 120 秒的明确估计，不冒充精确历史计时。

首试与最佳公开任务效果分别保留，附原始实际视频 / SHA-256、剩余差距与停止阶段。只有只读拒绝就明确无实际动作视频。普通技能改进、S0 控制经验和 F 测量分别记录；未进入 S0 不生成 S0 结果标签。

**并行上限先保持两个独立环境。** 旧单环境锁与槽位池互斥兼容；保留 14 GiB 可用 RAM 门槛；完整任务启动前要求 28 GiB 空闲显存，包含两份保守任务估计与 4 GiB 余量，不足就排队或降低并发。只读 CPU 采集沿用独立门槛。已保存的[第二次启动回执](parallel_startup_receipt.json)记录 2.232385 秒重叠、采样 RAM ≥42,511 MiB / GPU free 30,599 MiB；[第一次回执](parallel_first_startup_receipt.json)和[启动前 ID 拒绝](parallel_pre_native_failure.json)也保留。它们均为 0 motion / 0 S0 的只读验证，**双 S0 policy 内存峰值尚未验证**；历史并行验证与[原生几何证明版本](native_primitives_validation_runtime_pins.json)均保留；[surface-release 历史快照](surface_release_runtime_pins.json)亦保留；[contact-travel 历史快照](contact_travel_runtime_pins.json)亦保留；[grasp-preshape 历史快照](grasp_preshape_runtime_pins.json)亦保留；[GT-world 历史快照](gt_world_runtime_pins.json)亦保留；[contact-plane 历史快照](contact_plane_runtime_pins.json)亦保留；[本轮末次执行身份](runtime_pins.json)是精确 FK 入口对齐快照；[轮后当前软件身份](postround_software_pins.json)仅增加接口说明修复，不能倒填成旧实验版本。

<details><summary>共享软件更新与物理边界</summary>

schema 4 新增原生 cylinder / capsule 的精确几何身份绑定，117 项相关检查通过；[t24](t24_schema4_validation.json)和[t26](t26_schema4_validation.json)只完成离线几何 / helper 校验，没有物理资格。普通控制审计未发现 S0 门控混入，未放宽抓取或净空阈值。连续 ordinary → S0 → ordinary、实际接触效果和 held-entry F 仍未验证。

GT 保留全场景几何与实际可见性区分；不支持的 hfield 不能生成 ObjectEstimate，但原始几何、masks 和碰撞 occupancy 保留，不阻断其他对象枚举。共享预载修复未解决 t27 / t49 滑落；[完整形状放置修正](geometry_correction_receipt.json)的 64 项离线检查也不证明稳定抓握。原始测量见[证据与 SHA-256](evidence.json)。报告计数按[任务预算逐项记录](task_budget.json)重算；[progress 快照](progress.json)原样留存，不用其旧聚合字段代替当前账本。

</details>

### 先读这一段：今晚怎样做才有用

S2 看当前场景，先排好整件事。普通动作调用已有普通技能；只有选中的 in-hand 技能才调用 S0。S0 接收**行为短句 + wrist/object/finger 关键点**：短句指导生成方式，关键点决定几何与时序，移动和转动可以同时发生。动作前一次完成生成、检查、选择和冻结；执行中只测量并继续或停止，不 rehearsal、不临时换参考。

每个任务结束，必须留下至少一个明确结果：确认完成、接近完成待审核，或定位清楚的失败/阻塞。成功和失败都进入下一版：普通技能改共享代码，S0 experience 改构造建议，F 只收实际 S0 片段的测量。没有证据就不编经验，也不硬生成标签。

| 今晚补齐什么 | 最小可执行改动 | 怎样确认有用 |
| --- | --- | --- |
| 3D 感知 / 功能点 | 接入你授权的 simulation ground truth：分割 mask、稳定物体 ID、实测 pose、mesh/primitive 几何；接普通感知接口。工具动作显式指定工作点、方向/轴，避免以包围盒中心代替接触点。 | 在真实仿真观察中返回几何并驱动同一套 skill API；不读取任务评分、隐藏成功状态。GT 是仿真替代组件，不声称解决现实视觉。 |
| Ordinary ↔ S0 交接 | 保留连续场景和实际抓取，检查入口；执行预先编译的 wrist/object 参考，再交还普通控制。支持的手指模式才开放。 | 一段连续记录覆盖进入、S0、退出；不能重置物体、绑住物体或跳过 pickup。软件检查和物理验证分开。 |
| 每次结果回流 | runner 自动保存公开阶段测量；分别形成普通技能改进、S0 条件经验、F 样本候选。经验包可检索、可版本化。 | 下一次规划能读到适用经验和来源；未执行阶段保持 unknown，待审核通过不改写物理训练标签。 |
| 边移边转 | 短句 + 同时含位置/朝向变化的 keypoints，统一时钟加密 wrist/object；需要时明确 finger intent。 | 保存计划与实际对照；检查相对掌心转角、保持抓持和目标效果。F 未覆盖的入口保持 unknown。 |

### 当前按这四步推进

1. **先验证共用路径。** 利用已接线的代码，完成一个连续 ordinary → S0 → ordinary 任务片段。在预算和机器容量内使用最多两个环境槽位；只读双启动已验证，双 S0 policy 负载仍待测量。若失败是共用接口问题，修一次再复核；不要把同一问题复制到 50 个任务。
2. **逐任务完成一个冻结计划。** S2 从当前 scene 编排整件事，普通动作调用已开发技能；仅选中的 in-hand skill 走 S0。动作前完成所有 S0 候选生成、离线 C/I/适用 F 检查与选择，冻结完整调用链，然后执行一次。
3. **保留结果，快速推进。** 每项保存任务效果、首个失败阶段、计划/实际视频、耗时、版本。已经明确接受的历史结果不冒充今晚新跑；近成功标待审核。失败先定位共用原因；开发修复用新标签，不能覆盖首试。
4. **把改进交给下一项。** 普通技能改共享实现/适用条件；S0 经验增加有条件建议与反例；F 只收真实到达 S0 的测量。检查再冻结下一版，继续队列。

**吞吐量规则：** 每任务从首次规划起累计最多 30 分钟；到期保存首试与最佳公开结果、学习后转下一项。默认生成一个计划，只为明确几何问题增加最多三个有针对性的离线变体；不启动目标任务 rehearsal、不原样重试失败、不扫大参数网格。每轮开发最多一次有证据的修复尝试，仍失败就记录阻塞并继续其他可执行项；任务预算到期后不因共用修复而重置计时。普通技能按抓取/搬运、接触作业、转轴/螺纹、放置等家族复用，禁止把 50 个固定坐标脚本当成技能库。

**检查板口径：** 分列本轮进入 / 实际执行 / 确认通过 / 暂计通过待审核 / 失败 / 阻塞；每项链接实际视频、计划参考与失败阶段。另记首次规划时间、截止时间、剩余预算、实际槽位 / 并行状态、规划 / 仿真 / 排队耗时、技能复用次数，以及 S0 的抓持保持、相对转角、位置/朝向误差。自动 verdict、主人接受、真实物理效果与 F 标签各自保留。

**今晚不做：** 不重新下载大视觉模型，不重开全物体 probe campaign，不为凑数训练新 F，不提交/推送训练工作区。报告主页异步同步；本地页面先可见。单指 full-mode steering 如未通过实际接口和物理验证，明确列为未完成，不用普通按压冒充。

## 1. 谁负责什么 {#scope}

**S2 编排整个任务；S0 是控制器；in-hand reorientation 是调用 S0 的一种技能。** 一边持物一边单指按压是另一种待接入的 S0 技能。Experience 专门指导如何控制 S0，不是普通技能共用的经验库。

| 部分 | 负责什么 | 当前边界 |
| --- | --- | --- |
| S2 | 看到 scene 后生成完整 first-choice plan：顺序、技能/控制器、参数、预期效果、入口与出口条件。 | 完整混合调用链可编译、冻结；连续执行的物理验证正在进行。 |
| Ordinary skills | 使用提前开发、练习和验证的参数化代码，完成抓取、搬运、刚性持物转腕、接触作业、放下等。 | 已有参数化技能与契约；strike 支持工具工作点和方向，grasp 可分别指定抓取区域与整件工具几何，plan_grasp_scripted 可只读检查并返回条件性掌心终点；tool_contact_path 支持受保护的持工具接触路径。代码存在不代表全部已物理验证。 |
| S0 harness | 接收短句 + keypoints，检索 S0 experience，生成/加密参考，做离线检查和候选选择。 | 已接入 paired_keypoints → prepare_inhand_interval → execute_inhand_interval；准备必须在首个 motion tick 前完成。 |
| S0 + wrist adapter | 执行选定的 in-hand 参考：S0 控制手指，腕/臂适配器跟踪配套 wrist reference。 | 连续场景、真实状态/history、入口与出口检查、控制渐变均已实现；实际连续交接仍待验证。 |
| S0 experience | 告诉生成器：在何种物体、握姿、模式下，怎样选轴、时序、腕运动和手指参考。 | typed skill_id 查询已接入；新 lesson 按 runtime/mesh/条件匹配。当前选中包没有已审核 held-entry lesson，按压迁移尚未验证。 |
| F | 只估计 S0 片段的 trackability，不给普通技能或整个任务打成功概率。 | held-entry / full-mode 按压未验证，保持 unknown。 |
| Runner + measurements | 按冻结链执行，检查实际阶段条件，记录首次结果、视频、失败阶段和耗时。 | runner 已接入不可变结果 intake，分别产出普通技能提案、S0 lesson 与 F 样本候选。 |

保留 motion planning、IK、碰撞检查、普通技能代码、wrist/object 配对参考、冻结 S0、匹配物理设置及已有证据。保留五个动作标签 `strike | press | shake | turn | lever`；它们是生成词汇，不直接决定控制器。现有 `turn` 是腕与物体一起转；`actions.press` 是持物工具的按压行程。

## 2. 新任务：一条单向执行流程 {#execution}

下面把原来较长的流程合并为四步。**S2 的整任务选择放在最前面**，不是执行到一半再决定后续动作。普通技能的 rehearsal 属于开发阶段，不属于这里。

![Detailed single-execution graph](execution.svg)

### S0 子流程：短句和关键点各自做什么

```text
short instruction + S0 experience -> behavior / finger-reference construction
timed wrist/object keypoints -> coupled densification
merge -> offline effect/C/I/applicable-F checks -> selected reference -> freeze
```

短句例如：“沿锤柄长轴滚转，同时向右搬运，保持锤柄方向基本不变。”它 prompt 的是**参考生成器**；结合 S0 experience 选择构造方式、模式和 fine finger motion。冻结的 S0 policy 不直接接收自然语言。关键点明确 wrist/object pose、时间、轴/支点、接触意图和目标效果，供 densify 生成一致的密集参考。

普通技能直接绑定已有实现和参数，保留自身的规划、IK 和接触检查；不进入 S0 的参考生成与 F 流程。S2 可以在规划时选择其他适用的已有技能，执行中不靠逐个试技能来选答案。没有 in-hand 技能需求的任务，全程普通技能即可。

### 冻结什么；执行时还允许做什么

**动作开始前冻结：**完整有序 tool-call chain、每段技能版本/参数、所有选定 S0 参考及其 hash、经验/模型版本、阶段条件、允许的有界反馈、退出条件和评测口径。S0 候选的生成、densify、离线打分和选择都已结束；不能留到普通 pickup 后再搜索。已有技能内部可执行预先定义的闭环控制，但 S2 不临时增删阶段或替换已选参考。

未来的持物入口尚未发生，因此规划只能使用明确标记的 **expected entry**。预期姿态不能冒充观测，也不能让旧 F 自动变成有效的 held-entry 预测器。实际到达边界时测量握姿、接触、漂移和控制器状态，符合冻结的兼容条件才执行该参考；不符合或无法确认则停止并保留结果。若一个技能需要固定的局部坐标绑定规则，其规则和允许范围也必须预先冻结，不允许借绑定之名再生成/挑选轨迹。新手指参考同样基于预期入口提前构造，执行时核对实际入口。

候选选择先检查目标效果、C（碰撞/净空）和 I（可达性）；F 只有在输入与验证范围匹配时才参与，当前混合入口仍为 unknown。在合适候选之间比较时序/耗时。这里的 score/reward 是**离线候选评价**，没有执行候选，也没有修改 S0 的训练奖励。需要未来入口的规划预测只能标为条件预测；实际入口上将来的预测检查也只能接受/停止，不能重新排名换答案。

例子：`ordinary 抓取 → 第一次敲击 → 退出 → S0 边搬运边滚转 → ordinary 第二次敲击 → 放下`。所有阶段先编排好；相邻关键点允许同时有位置差和物体朝向差。可比较重叠运动与先转后移的计划时长，不能仅因为更短就跳过碰撞或跟踪条件。这是计划示例，不是已经完成的混合任务。

## 3. Development loop：每次结果怎样改进下一版 {#development}

![Development loop across frozen versions](development.svg)

只有这一层负责练习、修复和学习。目标任务的首次成功/失败都原样保留；诊断可以立即进行，变更只进入下一版。另做的 native 开发实验必须标为开发尝试，不能回填成该任务的首次成功。当前全物体采集仍关闭；本次主人另行授权的 daily50 开发实践按今晚计划执行。

| 经验去哪里 | 成功怎样利用 | 失败怎样利用 | 产物怎样进入下一次规划 |
| --- | --- | --- | --- |
| **普通技能库** | 提炼与任务坐标无关的参数化实现、适用几何和可测完成条件；经开发验证再入库。 | 从 trace 定位到接触策略、前置条件或实现问题；修共享技能，并检验没有破坏原成功条件。 | S2 用版本化技能契约选择/组合已有代码。不是把整条任务录屏当技能。 |
| **S0 experience** | 保存物体/握姿/模式/轴/速度/腕与手指参考之间的适用关系，以及测量证据。 | 保存有条件的失败反例；形成生成建议或经验证的拒绝规则，同时保留反证。 | 生成 S0 短句对应的行为参考前，检索少量相关规则，直接影响轴、时序、模式和 finger profile。 |
| **Trackability 数据 → F** | 已实际进入的 S0 片段，以实测入口、完整参考上下文和实际结果形成正例。 | 同样保存真实失败片段；分开 retention、相对转动/按压效果和 stable exit，未到达的阶段标 unknown。 | 按 source/object/task 分组训练与独立评估，单独校准；通过相应 domain 验证的模型才进入下一版 S0 候选评分。 |

**例子：**ordinary pickup 失败、尚未进入 S0 → 更新普通技能问题记录，后续 S0 标签为未到达；不能制造一个 S0 失败样本。S0 保持抓握但转角不足 → retention 成功、turn 失败，同时产生 scoped experience 和匹配的 F 标签。S0 转动成功而后续敲击没命中 → 任务失败，S0 片段仍按其自身效果记录。

每条新经验都能追到 `attempt_id / stage_id / runtime / reference hash / 实测证据`。同一次执行可支持多种产物，但不能被当成多次独立实验；当前场景的失败不自动变成所有物体的硬规则。

**如何证明有进步：**普通技能看未参与开发场景的首次完成；S0 experience 看固定生成器有/无该经验的迁移效果及误拒率；F 看独立分组上的辨别、校准和实际选择收益。只有旧日志可做回溯诊断，不能为未执行的备选方案编造物理结果。下一版冻结之后，再对新任务一次执行，结果回到步骤 1。

## 4. What a skill and an experience item actually contain {#formats}

### Skill = executable logic + a contract

The existing `s2_reusable_skills_v1` library records `api`, `controller`, `availability`, `F_scope`, `pre`, `contact`, and `post`. It describes required observations; it does **not** implement a generic predicate engine. Programs must perform the checks and stop when they cannot establish a prerequisite.

```json
{
  "skill": "guarded_press",
  "api": "guarded_press",
  "controller": "ordinary",
  "availability": "implemented",
  "F_scope": null,
  "pre": "Empty hand; current target surface and direction observed.",
  "contact": "Pointing finger approaches along the chosen direction with a bounded contact guard.",
  "post": "Guard/contact evidence and observed target effect; arrival alone is insufficient."
}
```

`inhand_reorient` and `inhand_finger_intent` now use `api: execute_inhand_interval`, `availability: implemented_unvalidated`. The latter requires explicit full-mode finger references. Software availability is not physical admission. Its required input includes measured grasp, poses, velocities, joints, contact evidence and compatible policy context. Adding a JSON row does not create a working skill. Version the library, implementation and router hashes together. Practice and validation precede library admission in the intended workflow. Record the tested hand/runtime, object conditions, parameter envelope and failure/unknown behavior; an existing implementation is not automatically an admitted skill. Target-task execution calls that frozen implementation without practicing it again.

### S0 skill experience = guidance for steering this controller

Ordinary skill contracts are reusable code/API guidance. **S0 experience is different:** it tells the agent how to command the frozen S0 for a selected in-hand skill under particular conditions. It neither stores the whole task plan nor turns every ordinary skill into an S0 skill.

The proposed planning boundary is `selected S0 skill + short instruction + timed keypoints + observed scene / explicitly expected entry + runtime/mode → relevant S0 experience → paired reference constructor → offline selection → frozen reference`. Execution later checks the actual entry against that frozen contract. The current API adds `ctx.experience(..., skill_id=...)` and `Memory.query_skill(skill_id, runtime_sha256=..., mesh_sha256=..., conditions=...)`. Unmatched or unreviewed held-entry evidence remains unknown.

The last explicitly selected guidance snapshot is `atlas/experience/93f89c5c…/manifest.json`, with **109 configurations** and representation `grasp_speed_heuristics_v1`. Selection is per process through `TN_EXPERIENCE_MANIFEST`; this is not a universal automatic default. Exact path and a real item are in the downloadable interface snapshot.

```text
<digest>/
  manifest.json                 # runtime identity + file hashes
  brief.md                      # compact usage instruction
  capabilities.jsonl            # mesh, effect, conditions, coarse guidance, outcomes
  conditional_failures.jsonl    # scoped failure observations
  accepted_sources.json         # provenance; retained audit payloads stay separate
  skill_lessons.jsonl           # optional reviewed, runtime-scoped S0 skill guidance
```

Each capability binds a mesh hash, effect/axis, S0 command mode, support/load/initialization conditions, coarse grasp guidance, motion timing and **separate success/failure/unknown counts** for acquisition, retention, turn and sequence. The target organization is **S0 skill → applicable conditions → reference-construction guidance and measured evidence**. Reorientation experience concerns axis/pivot, relative pose, timing and coordinated wrist motion; finger-press experience must concern full-mode finger profiles, supporting contacts, contact targets and effect delivery. Coarse wrist offsets are rounded to 5 mm; they are observed configurations, not safe bounds. Copies of one configuration are not independent configurations.

<details><summary>Expand a real capability item from the selected guidance snapshot</summary>

```json
{
  "asset": "hammerS_local_mocap",
  "capability_id": "exp_836fefdae5dfa9f6",
  "conditions": {
    "command_mode": "object",
    "initialization": "reference_reset_ground",
    "load": "unloaded",
    "scene_identity_status": null,
    "support": "horizontal_table"
  },
  "configurations": 1,
  "copies": 3,
  "effect": {
    "axis_convention": "physical_handle_centerline",
    "axis_own": [
      0,
      0,
      1
    ],
    "degrees": 90,
    "effect": "face_direction",
    "parts": [
      "shaft",
      "working_face"
    ],
    "point_own_m": [
      0.0,
      0.0,
      0.0
    ]
  },
  "heuristics": {
    "grasp": {
      "frame": "S0 wrist; object mesh origin",
      "object_axis_in_wrist": [
        0.46,
        0.89,
        -0.0
      ],
      "object_offset_mm": [
        60.0,
        -5.0,
        135.0
      ],
      "wrist_distance_mm": 150
    },
    "limits": "Observed configuration, not a validated tolerance or safe-speed range. Check outcomes before treating it as positive evidence. No recording choice, pose sequence or pickup is supplied.",
    "use": "Use the approximate wrist distance, approach direction and object-axis alignment to choose a new grasp from current geometry; use the observed turn speed as a starting value."
  },
  "limits": "Conditional measured example. Copies share one source configuration. Unknown phases are not successes; command speed is not measured object speed. Different grasp, scene acquisition or loaded use remains unvalidated.",
  "mesh_sha256": "dca3dd85ee1cf8440e65b244319bc0be00d46d080023c2061464590ed666df8f",
  "motion": {
    "active_duration_s": 6.0,
    "cycles": 3,
    "mean_command_deg_s": 15.0,
    "peak_relative_command_deg_s": 67.2974,
    "profile": "strokes",
    "seconds_per_cycle": 2.0,
    "wrist": "still"
  },
  "observed": {
    "acquisition": {
      "failure": 0,
      "success": 3,
      "unknown": 0
    },
    "complete_sequence": {
      "failure": 0,
      "success": 3,
      "unknown": 0
    },
    "exit_error_deg_each": [
      15.6,
      13.8,
      14.7
    ],
    "held_at_turn_end": {
      "failure": 0,
      "success": 3,
      "unknown": 0
    },
    "label_source": "public_measurement_review",
    "relative_turn": {
      "failure": 0,
      "success": 3,
      "unknown": 0
    },
    "relative_turn_deg_each": [
      82.8,
      86.8,
      82.1
    ],
    "retention_through_reviewed_piece": {
      "failure": 0,
      "success": 0,
      "unknown": null
    },
    "sampled_contact_through_turn": {
      "failure": 0,
      "success": 3,
      "unknown": 0
    }
  },
  "source_family": "ground_pickup_reference_252c10236e7109e5"
}
```

</details>

Current query results contain up to two selected examples and one matching failure, plus scoped observations, within an 8,000-byte budget. Exact-mesh and condition matching limit coverage; there is no proven general cross-object reasoning engine. A match reports `new_execution_prediction: unknown`. `apply_experience` records an evidence ID and plan hash and returns an unchanged plan. It neither fixes a trajectory automatically nor establishes a universal rejection rule.

**Implemented intake and optional typed lesson records; physical transfer not yet validated:** store the S0 skill ID, runtime/mode, applicability, reference feature being checked, construction advice or rejection condition, supporting and contradicting evidence, and validation status. Promote a hard rejection only after measuring both caught failures and falsely rejected successes on independent groups. Unmatched or unvalidated rules remain advisory/unknown. The trained 47-object package's 428 successful examples and 29 conditional rules have not automatically replaced the selected guidance snapshot.

## 5. Exact interfaces and validation boundaries {#interfaces}

<details><summary>Expand exact current signatures, extracted from source</summary>

```python
def get_observation(self, camera_names: Sequence[str] | None=None) -> DexObservation:
# s2/dexharness/cap/api.py:2845

def move_to_pose(self, observation: DexObservation, target_pose: Pose, *, arm: str='right', hand: HandCommand | None=None, tolerance_m: float=0.02) -> SkillResult:
# s2/dexharness/cap/api.py:3918

def grasp_scripted(self, observation: DexObservation, target: ObjectEstimate | Pose, *, arm: str='right', approach: Sequence[float]=(0.0, 0.0, -1.0), preshape: str='cup', closure: str='close', squeeze: float=1.0, close_ticks: int=40, lift_m: float=0.0, size_m: Sequence[float] | None=None, palm_yaw_deg: float | None=None, palm_gap_m: float=GRASP_PALM_GAP_M, held_object: ObjectEstimate | None=None) -> SkillResult:
# s2/dexharness/cap/api.py:7571

def guarded_press(self, observation: DexObservation, target: ObjectEstimate | Pose, *, direction: Sequence[float]=(0.0, 0.0, -1.0), max_travel_m: float=PRESS_DEFAULT_TRAVEL_M, presses: int=1, arm: str='right', guard_threshold: float=GUARD_TORQUE_RISE_FRACTION, speed_m_s: float | None=None, stay_s: float=0.0, retract: bool=True) -> SkillResult:
# s2/dexharness/cap/api.py:8845

def experience(self, thing, effect, grasp=None, *, skill_id=None):
# s2/outputs/harness_round/s0skill/tracknet/search/tn.py:781

def apply_experience(self, plan, result, recipe_id):
# s2/outputs/harness_round/s0skill/tracknet/search/tn.py:860

def strike(self, observation: DexObservation, target: ObjectEstimate | Pose, *, strikes: int=3, arm: str='right', speed_m_s: float | None=None, tool_point_palm: Sequence[float] | None=None, direction: Sequence[float] | None=None) -> SkillResult:
# s2/dexharness/cap/api.py:9545

def prepare_inhand_interval(self, observation: DexObservation, reference: PairedReference, target: ObjectEstimate, *, expected_arm_joints: Sequence[float], interval_id: str, recipe_path: str, clip_id: str, mesh_sha256: str, object_class: str, position_tolerance_m: float=0.02, rotation_tolerance_deg: float=15.0, joint_tolerance_rad: float=0.15, speed_limit_m_s: float=0.1, spin_limit_rad_s: float=1.0, transition_ticks: int=10, history_ticks: int=8, surface: ObjectEstimate | None=None, surface_part_ids: Sequence[int]=(), guard_threshold: float=GUARD_TORQUE_RISE_FRACTION) -> DexPlanResult:
# s2/dexharness/cap/api.py:9814

def execute_inhand_interval(self, observation: DexObservation, *, interval_id: str) -> SkillResult:
# s2/dexharness/cap/api.py:9914

def paired_keypoints(instruction: str, times_s: Sequence[float], palm_poses: Sequence[Sequence[float]], thing_poses: Sequence[Sequence[float]], finger_reference: Sequence[Sequence[float]], *, object_frame: str='world', mode: str='object') -> PairedReference:
# s2/dexharness/cap/s0_interval.py:72

def query_skill(self, skill_id, *, runtime_sha256, mesh_sha256, conditions):
# s2/outputs/harness_round/s0skill/tracknet/search/experience.py:277

def tool_contact_path(self, observation: DexObservation, path: Sequence[Pose], surface: ObjectEstimate, *, arm: str='right', speed_m_s: float=0.03, guard_threshold: float=GUARD_TORQUE_RISE_FRACTION) -> SkillResult:
# s2/dexharness/cap/api.py:8610

def plan_grasp_scripted(self, observation: DexObservation, target: ObjectEstimate | Pose, *, arm: str='right', approach: Sequence[float]=(0.0, 0.0, -1.0), preshape: str='cup', closure: str='close', squeeze: float=1.0, close_ticks: int=40, lift_m: float=0.0, size_m: Sequence[float] | None=None, palm_yaw_deg: float | None=None, palm_gap_m: float=GRASP_PALM_GAP_M, held_object: ObjectEstimate | None=None) -> DexPlanResult:
# s2/dexharness/cap/api.py:7670
```

</details>

| Boundary | Existing contract | Important limitation |
| --- | --- | --- |
| Perception → ordinary skill | `DexObservation.scene_geometry`, `ObjectEstimate`, `Pose(position, quaternion_wxyz, frame)` | Opt-in simulator GT: segmentation IDs, world pose, full mesh/primitive parts and source hashes; explicit `simulator_ground_truth` provenance. Metres / **wxyz**. No task-scoring metadata. |
| Skill → caller | `SkillResult(ok, skill, plan, execution, verification, error, diagnostics)` | `verification.passed` is `true`, `false` or `null`. Read `execution.final_observation`, `steps_executed`, `stopped_on_guard` and physical effect; `ok` is insufficient. |
| Selected S0 skill → experience | `ctx.experience(thing, effect, grasp=None, *, skill_id=None)`; `Memory.query_skill(...)` | Typed, scoped S0 advice. Runtime/mesh mismatch refuses applicability. Ordinary skills skip this call; no applicable lesson is a valid unknown result. |
| Experience → planner | `query_id`, `memory_digest`, `capabilities`, `observations`, `unsupported` | Guidance mode returns empty executable `recipes`. `apply_experience(..., recipe_id)` uses a capability ID despite the legacy parameter name. |
| Generator → S0 adapter | `thing[N,7]`, `wrist[N,7]`, `fingers[N,20]`, `has_interaction[N]`, at 50 Hz | Pose rows are xyz+wxyz; fingers are radians in the runtime joint order. `has_interaction` is a reference annotation, **not contact evidence**. Metadata must preserve frames, mesh, timing, mode and hashes. |
| S2 → S0 reference planner | `paired_keypoints(instruction, times_s, palm_poses, thing_poses, finger_reference, ...)` | Produces paired 50 Hz references; world or palm-relative object poses. Explicit fingers required; full mode builds consistent hand links. Instruction guides the generator, not the policy. |
| Freeze → measured entry → S0 executor | `prepare_inhand_interval(observation, reference, target, ...)` then `execute_inhand_interval(observation, interval_id=...)` | Prepare at tick 0, verify geometry/runtime and arm path, freeze hash and expected entry. Execute ID once; measure actual entry and stop on incompatibility. Physical handoff remains unqualified. |

The existing `tn.open → experience → score_many → write_chosen` chain is the **legacy full-reference generator**, not a completed hybrid executor. The ordinary program runner is `python -B -m s2.dexharness.cap.run ... --controller-policy hybrid`; it now permits the prepared interval route for explicitly labelled development. Unsupported geometry, entry or mode still refuses.

<details><summary>S2 → S0 planner: short instruction + keypoints; design only</summary>

```json
{
  "schema": "s2_s0_plan_proposal_v1",
  "implementation_status": "design_only_not_callable",
  "skill_id": "inhand_reorient",
  "instruction": "Roll about the hammer handle axis while carrying it right; retain the grasp and approximately preserve shaft direction.",
  "command_mode": "object",
  "object": "<observed body ID, physical mesh hash and calibrated frames>",
  "scene_observation": "<actual initial scene observation and timestamp>",
  "expected_entry": {
    "status": "predicted_not_measured",
    "pose_and_grasp": "<planned wrist/object/finger state>",
    "compatibility_gate": "<frozen tolerance, contact, stability and history conditions>"
  },
  "keypoints": "<timed wrist/object poses with axis/pivot/contact descriptions; position and rotation may change together>",
  "desired_effect": {
    "relative_turn_deg": 90,
    "wrist_translation_m": [
      0.2,
      0,
      0
    ],
    "active_duration_s": 6,
    "axis_line_mode": "carried_with_translation"
  },
  "finger_intent": null,
  "experience": "<pinned S0 skill-specific digest and applicable evidence IDs>",
  "return": "<selected dense wrist/object/finger reference, scores with scope/unknowns, provenance, pre/postconditions>",
  "timing": "Generate, densify, score and select before any task execution; no candidate rollout."
}
```

</details>

<details><summary>Frozen S0 reference + actual entry → executor; design only, not callable</summary>

```json
{
  "schema": "s2_s0_execute_proposal_v1",
  "implementation_status": "not_implemented",
  "skill": "inhand_reorient",
  "command_mode": "object",
  "scene_session_id": "<same live session>",
  "object_id": "<observed body identity>",
  "runtime_identity": "<checkpoint, profile, geometry and physics hashes>",
  "entry_observation": {
    "timestamp_s": "<measured>",
    "wrist_pose": "xyz+wxyz in named world frame",
    "object_pose": "mesh-origin xyz+wxyz in same frame",
    "palm_from_wrist": "calibrated fixed transform",
    "wrist_velocity": "6D measured",
    "object_velocity": "6D measured",
    "hand_q": "20 measured joint angles",
    "hand_qd": "20 measured joint velocities",
    "contacts": "per-finger measured contact + provenance",
    "actuator_targets": "current commands",
    "history": "compatible S0 observation/action history, not an ideal reset"
  },
  "reference": {
    "artifact": "<paired dense arrays>",
    "sha256": "<hash>",
    "dt_s": 0.02,
    "frame_transforms": "<world/palm/wrist/mesh transforms>",
    "entry_and_exit_context": "<included>",
    "lookahead_rows": 40,
    "frozen_before": "all task execution, not just this interval"
  },
  "effect": {
    "kind": "relative_turn",
    "axis_frame": "object_mesh",
    "axis": [
      0,
      0,
      1
    ],
    "signed_degrees": 90,
    "pivot": "<geometry-grounded point and frame>",
    "translation_world_m": [
      0.2,
      0,
      0
    ],
    "active_duration_s": 6,
    "axis_line_mode": "carried_with_translation"
  },
  "preconditions": "<measurable readiness predicates + frozen tolerances>",
  "postconditions": "<retention, requested turn and stable exit predicates>",
  "F": {
    "value": null,
    "scope": "s0_interval",
    "status": "unvalidated_held_entry"
  },
  "evidence_ids": [
    "<retrieved before generation>"
  ],
  "entry_policy": "Compare measured state to frozen expected-entry conditions; accept/stop only; no candidate generation or reselection."
}
```

</details>

The handoff must keep the same scene and object; transfer current actuator targets; initialize S0's observation/action history through a validated method; preserve its future-reference context; and check the terminal grasp before ordinary holding resumes. After S0 starts, maintain that history coherently. An arbitrary ordinary-control history cannot be assumed to be valid S0 history. S0 receives up to 40 future rows (~0.8 s); a 30-row local predictor window alone must not discard that context.

### S0 与指定外部部件接触：当前接口

`prepare_inhand_interval(..., surface=ObjectEstimate, surface_part_ids=[...], guard_threshold=0.30)` 在动作前冻结指定部件、形状、入口 pose 和有界区域；不传 surface 的调用保持原行为。只有持有工具可接触这些部件，同一夹具的其他部件仍受保护。准备时检查精确快照，实际入口用冻结容差；部件只可在固定区域内运动，不重新绑定参考。

Guard 覆盖 history、进入过渡、参考和退出过渡。停止会保存实际完成行数并保持当前命令。记录中的 `surface_path` 带 tick、phase、reference_row 和逐部件 pose，可用于累计转角/位移；单个终点 quaternion 不能证明转了多圈。接触许可、保住工具、S0 跟踪与任务效果分别记录。当前保守几何检查和 1 mm 路程余量仍需真实执行验证。

## 6. Moving while rotating: the construction rule {#paired}

Let `T_WP(t)` be the measured/commanded palm transform and `T_PO(t)` the object transform relative to the palm. Construct the object trajectory as:

```text
T_WO(t) = T_WP(t) · T_PO(t)
ordinary rigid grasp: T_PO(t) stays fixed
in-hand motion:       R_PO(t) changes while the grasp is retained
```

The S0 wrist reference is obtained using the calibrated wrist↔palm transform. **Two timed keypoints can differ in both translation and rotation.** Interpolate translation and orientation on the same clock; preserve intended pivot/axis and velocity continuity. Save both dense trajectories. Multi-turn motion also needs a signed unwrapped angle/cycle declaration: endpoint quaternions alone lose complete revolutions.

<details><summary>Expand a paired-keypoint coordinate example — not a task reference</summary>

```json
{
  "status": "coordinate illustration only; proposed schema; not an executable hammer grasp",
  "frame": "world",
  "pose_layout": "xyz metres + quaternion wxyz",
  "keypoints": [
    {
      "name": "K3",
      "time_s": 0,
      "wrist": [
        0.4,
        0,
        0.3,
        1,
        0,
        0,
        0
      ],
      "object": [
        0.46,
        0,
        0.36,
        1,
        0,
        0,
        0
      ]
    },
    {
      "name": "K4",
      "time_s": 6,
      "wrist": [
        0.6,
        0,
        0.3,
        1,
        0,
        0,
        0
      ],
      "object": [
        0.66,
        0,
        0.36,
        0.7071067811865476,
        0,
        0,
        0.7071067811865476
      ]
    }
  ],
  "motion": {
    "relative_roll_deg": 90,
    "axis_object": [
      0,
      0,
      1
    ],
    "axis_line_mode": "carried_with_translation",
    "profile": "minimum_jerk",
    "command_mode": "object"
  }
}
```

</details>

The hammer comparison demonstrated a 90° handle-axis roll during a 20 cm wrist translation over 6 seconds. Nominal overlap tracked; retained-turn/clearance checks were 4/6 overlap versus 3/6 sequential. This was a floating-hand study with all-S0 acquisition, not a hybrid scene success or proof that overlap is more reliable.

**Implemented paired generator:** wrist/object endpoints and timing are explicit; simultaneous translation and rotation do not require a stationary insertion. Task constraints still distinguish a carried axis from a scene-fixed axis. The current `axial_roll` guard permits translation along a fixed axis line, so blindly applying it would reject valid sideways carry-and-roll. For a screwdriver engaged in a screw, the scene-fixed axis may be correct. For a free carried hammer, compare shaft direction and axis position against the moving intended path. Keep dense collision/IK/support checks and one owner of wrist commands.

## 7. Single-finger S0 steering: press means three different things {#finger}

| Request | Controller/reference | Current status |
| --- | --- | --- |
| Empty-hand fingertip press | Ordinary `guarded_press`: point index, move along approach, bounded contact guard. | Implemented skill; guard/contact is not proof of button activation. |
| Press with a held tool | Existing `actions[].kind = press`: wrist and tool move together and return. | Legacy reference primitive; not individual finger steering. |
| One finger presses while other fingers retain an object | S0 **full mode**, with wrist/object references plus explicit finger targets. | Compiler/API exposed as `inhand_finger_intent`; runtime regenerates consistent hand links. Physical contact/effect and admission remain unvalidated. |

The current checkpoint's full mode exposes hand and object references (`availability=[1,1]`); object-only mode masks finger/hand-link references (`[0,1]`). The checkpoint does not receive the English word “press.” A compiler must translate the intention into geometry-grounded finger reference motion.

**Construction contract, before execution:** identify the target and chosen finger; declare the expected stable entry; construct the finger contact path/profile with hand kinematics; specify supporting-finger posture, a smooth bounded motion and a stable exit. Freeze the complete reference. At execution, measure the actual entry and check its compatibility before running it; do not synthesize a new profile after pickup. Conceptually:

```text
q_ref(t) = q_expected_entry + finger_mask ⊙ joint_direction × amplitude × smooth_profile(t)
```

Validate joint range/velocity, fingertip reach and allowed contact before execution. Regenerate consistent hand-link references through the runtime. Supply the full wrist/object/finger context, not an override written on top of S0 actuator outputs. Supporting references express a goal; S0 may still move those fingers, so measure their behavior and retention.

<details><summary>Full-mode finger-intent request; design only</summary>

```json
{
  "schema": "s2_s0_plan_proposal_v1",
  "implementation_status": "not_implemented",
  "skill": "press_in_hand",
  "command_mode": "full",
  "entry_and_reference": "Build full wrist/object/finger references from explicitly expected entry before task execution; compare actual entry against frozen conditions at execution.",
  "finger_intent": {
    "finger": "index",
    "target_body": "<observed target identity>",
    "target_feature": "<publicly observed button/trigger>",
    "target_point": "<xyz, metres, named target frame>",
    "press_direction": "<unit vector in named target frame>",
    "travel_m": "<mechanism-derived, frozen before execution>",
    "profile": "smooth_press_hold_release",
    "duration_s": "<declared>",
    "supporting_fingers": "Reference posture constructed before execution; actual entry checked for compatibility."
  },
  "construction": "geometry/kinematics -> joint profile and consistent runtime hand-link references",
  "success_effect": {
    "signal": "<observed target travel or activation>",
    "threshold": "<declared from target mechanism before execution>",
    "retained_object": true,
    "stable_exit": true
  },
  "F": {
    "value": null,
    "scope": "s0_interval",
    "status": "unvalidated_full_mode_finger_effect"
  },
  "instruction": "Use the index finger to press the declared target while other fingers retain the object."
}
```

</details>

A historical `motion_gen.build_finger(...)` exists, but derives its posture/profile from a recorded hold and often freezes wrist/object motion. Reuse its waveform and limit-checking logic; replace recorded-entry assumptions with explicit expected-entry construction and an actual-entry compatibility gate. Old amplitude/gain results are not current-checkpoint limits. Joint tracking alone cannot prove a press: measure correct fingertip contact, target travel/activation, unintended contacts, object retention and stable exit. F for this full-mode skill is unknown and needs finger-reference/contact features and matching labels; the existing object-mode F cannot certify it.

## 8. Evaluation: definitions, denominators and thresholds {#metrics}

### Physical measurements, kept separate from task verdicts

Use synchronized actual wrist/palm/object poses, hand joints, measured contacts, support geometry and visible target state. Preserve the reference, actual record and runtime hashes. Missing/occluded/nonfinite evidence stays unknown. These are operator measurements; the planner does not read private task scoring.

| Measurement | Construction | Scope/status |
| --- | --- | --- |
| Pose tracking | `e_pos(t)=‖p_actual−p_ref‖`; `e_rot(t)=angle(R_ref⁻¹ R_actual)`; report mean, p95, maximum and first threshold crossing per phase. | Existing diagnostics. Native sticky failure uses 50 mm / 45°; too loose to establish a useful grasp or tool alignment. |
| Acquired/ready | Last 25 samples: every row ≥5 mm whole-mesh support clearance and ≥1 contacting finger; ≥80% rows with ≥2 fingers; relative position excursion ≤5 mm and relative orientation excursion ≤10°. | Existing development readiness check, about 0.5 s. This is not a universal task threshold or a proven S0 entry certificate. |
| Retention | Continuous contact; loss duration/first loss; multiple-finger fraction; support separation for free-held motion. | Legacy full-reference labels additionally use ≥5 mm clearance and ≥80% two-finger coverage. Intentional tool contact requires its own allowed-contact definition. |
| In-hand turn | Compute `R_PO=R_WP⁻¹R_WO`; accumulate signed small rotation increments projected onto the declared, consistently transported axis; also compare final relative orientation and shaft/face alignment. | Legacy generated-piece labels require delivered/requested turn 0.8–1.2 and final increment error ≤20°, conditional on acquisition/retention. A falling object does not pass. |
| Move + turn | Track wrist translation, relative-turn error, retention, phase overlap and time to both goals; report axial wobble against the moving intended shaft path. | Additional proposed standard report. Compare identical endpoint goals and matched speed profiles; retain longer-condition follow-up when assessing drops. |
| Single-finger press | Selected joint/fingertip error, amplitude gain, lag; correct target contact; target displacement/activation; other-finger excursion; held-object drift/drop. | Proposed current-runtime skill assessment. No universal force/travel threshold yet; freeze values from the target mechanism before the trial. |
| Controller handoff | Command discontinuity, joint/pose/velocity discontinuity, first-contact loss, history/mode validity; observed entry and stable exit. | Actual-state warmup, ramps and phase boundaries are recorded by the new host path. Physical qualification is pending. A reset or welded object is not a valid handoff. |
| Whole task | Observe every requested physical effect and final state, preserving automated verdict and any owner acceptance separately. | Tracking or a high F is never a task pass. Keep automatic, explicitly owner-accepted and provisional-pending-review outcomes separate. Provisional completion advances the work queue; it does not establish an unobserved physical effect or change training labels. |

Settling limits apply to the entry/exit windows, not to deliberate in-hand motion throughout the active interval. Precision requirements must come from the requested physical effect. Do not loosen a threshold after seeing the result; a new metric version leaves prior results intact.

### First-attempt and experience metrics

- **Completion rate:** completed first attempts / all declared held-out tasks. Report automated and owner-accepted results separately. Unsupported/refused/unknown tasks stay in the denominator and are broken out, rather than disappearing.
- **Provisional progress:** report near-completion cases awaiting owner review separately from confirmed success. Preserve the automatic verdict and actual phase labels; approval/provisional status never fabricates contact or effect measurements.
- **Execution coverage:** tasks actually executed / declared tasks. Report conditional success among executed tasks alongside overall completion.
- **Experience benefit:** difference between frozen memory/no-memory policies on the predeclared transfer cohort, with counts and group-aware uncertainty. Distinguish retrospective rejection of existing failures from actual new first-attempt success.
- **Rule precision:** flagged failures / all flagged known outcomes. **Failure coverage:** flagged failures / known failures. **False rejection:** flagged successes / known successes. Report unknown/unmatched coverage separately; do not claim every failure is rejectable.
- **Efficiency:** observation, retrieval, generation, C/IK, F inference, lock waiting, model loading, controller switch, simulated execution and rendering time. Track candidate count and native executions; an evaluated task has zero rehearsal executions.

### F: outcome prediction, not a universal score

For held-entry reorientation, the proposed target is retained grasp **and** requested relative motion **and** stable exit during that S0 interval. Use actual entry, physical mesh, wrist/object trajectories, command mode and required reference/history context; add finger references/contact intent for a future pressing model. Train component outcomes with masks for unreached phases and an explicit whole-interval outcome. Ordinary stages have `F=null, not_applicable`; unqualified S0 stages have `F=null, unknown`.

Assess on independent source/mesh/task groups: AUROC/AUPRC, balanced accuracy, success/failure recall, false acceptance, Brier score, log loss, calibration bins and abstention coverage. Fit calibration only on a separate calibration split; freeze thresholds before independent assessment. Calibrating probability scale cannot repair wrong labels or a missing held-entry domain.

Current legacy F used 18,432 references over 47 meshes (20 nonfinite records excluded): 10,108 fit, 4,148 stopping, 4,156 calibration. Its five heads are acquisition, retention, relative turn, native tracking and whole piece; input includes 256 sampled paired rows plus full-rate summaries. Stopping-set whole-piece AUROC **0.854**, balanced accuracy **0.770**, log loss **0.377** are development results, **not held-entry or independent task validation**. The earlier ~30-step idea is not this model's deployed input contract. No currently installed probability validates the proposed hybrid handoff or finger-press interval.

## 9. 已实现什么；还要证明什么 {#next}

1. **3D + functional points:** simulator GT connected through the normal API and checked in a live t03 startup. Exact compound-tool mesh identity is checked for S0. `grasp_scripted(..., held_object=...)` preserves full tool geometry while gripping a local region; `strike(..., tool_point_palm=..., direction=...)` preserves the chosen wrist orientation.
2. **Frozen paired references and continuous handoff:** compiler, collision/IK planning, prepare/execute APIs, actual-state history, entry/exit gates and transitions implemented. Software tests pass; one actual continuous ordinary → S0 → ordinary execution must still establish compatibility.
3. **Full-mode finger intent:** explicit finger references and FK links are wired. No new current-runtime press/retention effect has been demonstrated, so it is not an admitted pressing skill.
4. **Result → learning:** automatic runner intake and typed compact S0 retrieval are wired. No applicable reviewed held-entry lesson is claimed for this first t03 attempt. New evidence needs review and transfer checks before promotion.
5. **Remaining measurement:** actual task completion, handoff validity, transfer of learned guidance and held-entry F qualification. F remains unknown; no blanket training or new all-object probes tonight.

These implementation states do not replace native evidence. The authorized daily50 development queue preserves original attempts and uses new labels for repairs.

## 10. Learner 对照、纸面推演与吞吐量 {#review}

**本轮结论：优先把现有组件接成可重复使用的技能学习循环。** 我们已有 ASPIRE 派生的 runtime、session、trace 和验证组件，当前普通技能路由和 S0 经验检索也存在。缺口主要在当前混合流程的衔接、功能点约束、学习产物的实际消费和验证，不是缺少另一套 agent 框架。以下保留实施前的源码/文档对照与 thought experiment；最新实现与实际执行状态见顶部 dated plan。没有运行对照项目。

### 和哪些项目比较，借什么

按机制相关性选机器人项目，另选两个高关注通用 agent 项目作工程参照；**这不是“论文引用数最高”的排名，也不把 GitHub stars 当机器人能力。** GitHub API 取样时间为 2026-12-16；原始数值、链接和源码摘要 hash 在 [comparison_sources.json](comparison_sources.json)。

| 官方来源 | 值得借鉴的具体机制 | 本 harness 的已有部分 / 应补部分 |
| --- | --- | --- |
| [ASPIRE](https://github.com/NVlabs/ASPIRE) · 1,142 stars | 从逐技能 trace 诊断，把开发中验证过的修复变成未来可复用技能。官方 host setup 使用 SAM3、pyroki/cuRobo 等组件。 | 已移植多项运行与记录组件。复用这些能力，接通当前 ordinary/S0 的产物更新；不导入目标任务上的迭代试跑。 |
| [Voyager](https://github.com/MineDojo/Voyager) · 7,376 stars | 自动课程、可检索的可执行技能库、环境反馈驱动的改进；新任务可单独加载已有技能库。 | 借鉴“下一任务确实调用学到的代码”，以及按缺失能力选任务。Minecraft 技能不能直接成为机械手控制器。 |
| [ReKep](https://github.com/huangwl18/ReKep) · 1,002 stars | 用功能关键点之间的阶段/路径关系表达任务；闭环维护约束。公开 demo 的部分感知直接来自仿真，真实感知管线未全部包含。 | 借鉴锤面—钉头、工具尖端—接触面的关系。保留预声明的技能内反馈；不照搬在线重新生成任务或它的 OmniGibson 环境。 |
| [VoxPoser](https://github.com/huangwl18/VoxPoser) · 842 stars | 把语言意图落到可组合的空间目标/约束，连接几何规划。 | 在现有 C/IK 与 mesh 上表达工作面、接近方向、通道和接触关系；不为同一问题另建一套体素规划系统。 |
| [Deep Agents](https://github.com/langchain-ai/deepagents) · 32,026 stars | 按需加载 skills、持久状态、长上下文压缩和 trace。 | 学习产物应短小、可检索、可追踪；不要每个任务重读全部历史。现有进程/文件接口能承担的部分不另装框架。 |
| [OpenHands](https://github.com/OpenHands/OpenHands) · 95,627 stars | 可复用 agent backend、持久运行与任务自动化接口。 | 借鉴减少重复环境启动与任务交接。其通用编程能力不证明机器人技能或手内运动可行。 |

[AgentDexSpan](https://arxiv.org/abs/2612.10606) 仍是“离线编译物理技能、在线组合”的论文参照；本轮没有从论文页确认到官方代码仓库，因此不编造其 GitHub 热度或安装状态。

### 已下载却未接通的模型：确实有

| 模型 | 现在核实到什么 | 对当前 throughput 的建议 |
| --- | --- | --- |
| 本地 SAM 2.1 large + CLIP | 两个实际权重文件约 449 MB 和 354 MB；服务中已有对应后端。仅检查文件/源码，本轮未加载推理。 | 继续复用已有 segmentation + RGB-D；先确认实际失败是否来自 mask/定位。 |
| SAM3 | 配置的 `sam3.pt` 不存在，服务返回 unavailable。旧说明中的权限错误是历史记录，本轮没有重新检查账号权限。 | 若文本选物成为实际瓶颈再接，不把升级 segmentation 当所有失败的修复。 |
| [SAM 3D Objects](https://github.com/facebookresearch/sam-3d-objects) | 本地 `checkpoints/` 有 19 个文件，13,105,847,614 bytes，约 **13.1 GB / 12.2 GiB**；配置的推理代码目录不存在，服务没有可用后端。 | 已有权重无需重下；真正接入仍需代码、环境及尺度/坐标验证。已有真实 mesh 的 daily50 先不靠生成 mesh 替换它。只在未知形状/遮挡补全有实际需要时接。 |
| [DINOv2](https://github.com/facebookresearch/dinov2)，ReKep 的关键点特征 | ReKep 公开代码使用 `dinov2_vits14`；我们的配置服务未发现 DINO 后端，所查 torch checkpoint cache 也没有对应项。 | 若功能点跟踪成为瓶颈，优先评估这个较窄的补充；它提供特征，不直接输出可信完整 6D 持物状态。 |
| [FoundationPose](https://github.com/NVlabs/FoundationPose) | 官方支持已知模型/参考视图的 6D 物体位姿估计与跟踪；本轮未在我们的配置路径发现接入。 | 对“已知 hammer mesh、需要实测 held pose”的问题，比重新生成形状更直接；只有当前姿态观测不够用时才接，仍需遮挡与轴向歧义验证。 |
| [VGGT](https://github.com/facebookresearch/vggt) | 官方预测相机参数、深度和点等场景几何。 | 当前有标定与深度，不把相机/场景重建作为今晚主线。 |

文件存在不等于推理通过；本轮未验证这些权重的模型加载或精度。模型目录与文件大小的只读核实也保存在下载的来源快照中。

### Learner 真正需要补的五处

1. **当前流程的技能更新出口。** 每次结果给出一个可执行的 shared-skill 修改、一个带适用条件的 S0 构造建议，或一条真实 F 样本；也可以明确“没有足够证据更新”。记录下一版哪个生成决策用了它。已有存储/验证代码可复用，报告文字本身不算学会。
2. **功能点与入口/出口的契约。** 抓取要服务后续工作姿态，strike 对准锤面而非物体原点。相邻技能检查实际留下的握姿、工具功能点和控制器历史。ordinary → S0 → ordinary 已完成软件接线，当前关键检查是实际连续场景中的兼容性与保持抓持。
3. **冻结策略内的有限反馈。** 提前固定动作序列、参考和反馈规则；运行时允许已有技能根据当前观测执行预声明的有界对准/接触控制。不能每次微小定位误差都停下等 S2 重写程序，也不能借此隐藏新候选选择。S0 的参考只允许预先约定的坐标绑定，超出适用范围就停止。
4. **按原因学习失败。** 区分感知、生成/IK、普通技能、handoff、S0、数值物理和任务效果。已发现过的 solver 数值问题不能直接变成“S0 不会这种转动”的经验；检查运行版本和测量有效性。暂过待审也不能自动转成 F 的物理成功。
5. **以迁移和解题速度选下一项工作。** 优先处理阻塞多个任务的共性问题；同一类小偏差入队，继续覆盖任务。每条技能保留来源、适用范围、在另一场景的复用结果；不是为了 50 个任务创建 50 个坐标脚本。

### Thought experiment：逐个走一遍会在哪里出问题

| 情形（纸面推演） | 路由和构造 | 暴露的问题 / 应怎样学习 |
| --- | --- | --- |
| 只需拿起、搬运、放下 | 全程 ordinary；无需 F 或 S0 experience。 | 不能因框架默认加载 S0 而增加耗时。失败先归因普通 grasp/contact。 |
| 锤子先敲一个方向，再敲另一个方向 | S2 先确定第二次工作的锤面姿态，再安排 free-space move-and-roll，之后 ordinary strike。 | 只让物体转到角度、不检查工作面对准目标，会“跟踪成功、任务没碰到”。生成和验证要使用功能点关系。 |
| 抓握/转动完成，但锤面离核桃还差一点 | 保留实际动作证据，工作进度暂计通过并待主人审核，继续下个任务。 | 更新 strike 的功能点/入口误差诊断；实际成功的 S0 片段可按物理标签学习，核桃接触/破裂未发生就不能标发生。 |
| ordinary pickup 留下的握姿与预计稍有差异 | 执行冻结的兼容条件/局部坐标绑定规则，或停止；不重新试几个 S0 参考。 | 缺少 handoff 状态观测/兼容性，任何更强 3D 生成模型也不能单独修复控制器切换。 |
| 螺丝刀或桌腿已啮合，需要多圈转动 | 约束工具轴与机构轴；旋转次数用 unwrapped angle，必要平移沿机构允许的方向。 | 不能把自由锤子的横向 move-and-roll 直接泛化到啮合任务；quaternion 端点相同也可能已经转了整圈。 |
| 持物时用一个手指按开关 | S0 full mode，提前生成对应 finger reference 与支持手指/物体参考。 | object mode 屏蔽手指参考；换语言动词不等于换控制行为。测量按压效果与持物稳定分别入库。 |
| 多个任务反复卡在同一个静态检查/运行缺陷 | 记录一项共享 blocker，集中修一次；保留各任务的 first result。 | 静态拒绝不能证明物理不可能，也不应不停扩大候选网格消耗一夜。 |

### Rotation 和 translation 怎样真正联合生成

保留 `T_WO(t) = T_WP(t) · T_PO(t)`，wrist/object/finger 使用同一个时钟；先满足末端工作的功能点、轴和接触条件，再选择中间路径。自由搬运默认考虑重叠运动，不强制“抬起—停住—转—停住—移动”。若净空、握姿、终点精度需要，可在离线候选中改变相位与速度；啮合转动则受机构轴约束。

比较候选时看**联合运动**的速度/加速度、相对转动、保留接触和终点误差，不能分别说“单独搬得动”和“单独转得动”就当作组合通过。未来 F/experience 也需要记录这类联合条件。现有锤子实验说明一个配置可重叠执行，并缩短活动段时间；4/6 对 3/6 的小样本不能证明普遍提高成功率。

### 推进方式（审查时提出，现已纳入顶部 dated plan）

- **复用现有进程、技能和 trace。** 同一任务复用 scene/session；允许资源条件下复用模型进程，任务之间做明确 scene reset。普通任务不加载 S0。相同 observation/mesh 的可缓存静态工作复用；不同状态/版本不误用缓存。
- **候选有上限，native 首试一次。** 建议先 1 个主方案，最多 3 个针对性离线变体，批量做 C/IK/适用 F；上限耗尽就记录原因。每任务总预算固定为从首次规划起累计 30 分钟，标签 / agent / 重启不续时；启动前核对剩余预算，不改变既有计分历史。F 未验证不伪造概率；它不应阻塞已验证普通技能。
- **优先级：接通一个完整 mixed skill → 功能点与终端对准 → 三种学习产物回流。** 其它 ordinary 可做任务继续推进；不等全部 3D 模型、所有 F domain 和完整新框架就绪。关键共享物理/控制缺陷修一次，任务专属小偏差进入待审/开发队列。
- **任务按技能家族推进。** 抓取/搬运、工具击打、自由持物重定向、啮合转动、持物按压、放置释放；复用现有低层技能，再积累少量组合技能。轮换物体/方向/场景检验复用，而非对一个任务无限雕刻。未实现的技能明确不可调用。
- **只报告有用的吞吐量。** 每小时关闭的任务数（确认通过/暂过待审/失败或阻塞分列）、native/规划/等待/渲染耗时、被其它场景实际复用的技能数。已有视频直接保存，报告发布异步；不为每次轻微修改重做整套渲染或广泛回归。

目标是让 50 个任务积累出少量可组合、可参数化、知道适用范围的技能，以及“何时用 S0、怎样构造其参考”的证据。首次看到后续任务时允许使用之前任务已冻结的经验；同一个任务的开发重试始终保留其原始首次结果。

### 主人最新口径：近成功先暂过，待审核

对于主人举例的敲钉子/核桃式接近完成情况，工作进度标为 **暂计通过 · 待主人审核**，附原始视频、record hash、差距和自动判定，随后继续任务。不是把每种失败都认作“差一点”，也不为了显示一个 PASS 改动原始轨迹或判定。

记录分开：`progress = provisional_pass`、`review = pending_owner`、原始 task verdict、实测各阶段结果。审核后改审核状态并保留修订历史。已获主人明确接受的旧记录不降级为待审。暂过数和确认通过数同时可见；暂过/主人接受不自动改写 contact、fracture、retention、turn 等训练标签。

**审查范围说明：**网页检索工具未返回结果，本轮改读官方 GitHub README/API 和论文 HTML。源码检索误包含旧版 host-side `admission.py` 的说明/部分实现；未读取任务 `rule.py`、`task.json` 或私有判分输出。这段记录对应实施前审查，不作为任务 planner 或执行验收。后续实际执行由独立 fresh planner 规划，结果单独记录。

## 11. Source map and downloads {#sources}

This report is grounded in inspected implementation and contract snapshots. **Implemented**, **demonstrated in one configuration**, and **proposed** are different states throughout the page. Source fingerprints, exact signatures, a real experience fact and the proposed request are available in [interfaces.json](interfaces.json). The detailed document is [HARNESS_DESIGN.md](HARNESS_DESIGN.md).

### 图示参考：借鉴结构，不移植评测结论

这里的图是按本 harness 重画的。只采用“提前开发可复用能力、在线组合执行”的组织方式；论文里的探索/修复不进入我们的目标任务首试流程。

| 一手来源 | 借鉴到本页的部分 | 在这里的边界 |
| --- | --- | --- |
| [AgentDexSpan — Spanning Dexterous Manipulation via Agent-Explored Skill Bases](https://arxiv.org/abs/2612.10606), Fig. 1–2 | 把技能发现/编译和后续组合执行分开，中间用紧凑可复用技能连接。 | 普通技能提前练好，S2 在新场景组合；不声称论文结果已在此复现。 |
| [ASPIRE — Agentic /Skills Discovery for Robotics](https://arxiv.org/abs/2607.00272), Fig. 1–3 | 用逐技能执行 trace 诊断问题，把验证过的修复积累成后续可检索技能。 | 修复进入独立开发循环；目标任务不做它的候选试跑/迭代选优。 |

出处与采用范围也保存在 [paper_sources.json](paper_sources.json)。

| Source | What was checked |
| --- | --- |
| `s2/dexharness/cap/skills/library.json` | Skill fields and availability · SHA `0fd05e7b1aa6` |
| `s2/dexharness/cap/controller_policy.py` | Routing, unknown F and refusal · SHA `a64fac402428` |
| `s2/dexharness/cap/api.py` | Ordinary callable signatures · SHA `3186835c26cb` |
| `s2/dexharness/cap/contracts.py` | Pose and SkillResult fields · SHA `bc37301ac11d` |
| `s2/outputs/harness_round/s0skill/tracknet/search/tn.py` | Experience/planning calls · SHA `d1f1f5d42c0f` |
| `s2/outputs/harness_round/s0skill/tracknet/search/experience.py` | Retrieval, byte limit and evidence-only apply · SHA `bacb76c8ab33` |
| `s2/outputs/harness_round/s0skill/tracknet/probe/heuristic_memory.py` | Coarse heuristic construction · SHA `745feefa0b72` |
| `s2/outputs/harness_round/s0skill/tracknet/model/CURRENT_S0_CONTRACT.md` | Installed F identity, domain and measurements · SHA `481ef9f3aff1` |
| `s2/outputs/harness_round/s0skill/tracknet/model/tn_envelope_data.py` | Whole-piece label construction · SHA `16c77c909fa9` |
| `s2/outputs/harness_round/s0skill/tracknet/model/tn_v25_data.py` | Readiness measurement · SHA `c06d0c9c5032` |
| `s2/outputs/harness_round/s0skill/tracknet/motion/handoff.py` | Acquisition and precision diagnostics · SHA `7a3f68ed0d66` |
| `s2/outputs/harness_round/s0skill/tracknet/motion/motion_gen.py` | Historical finger-reference construction · SHA `58b81df335b6` |
| `s2/outputs/harness_round/s0skill/tracknet/runner/S2_PLAN.md` | Legacy stationary turn restrictions · SHA `a032f1aa6757` |
| `s0/README.md` | Current checkpoint and reference modes · SHA `24dee4b2baf1` |
| `s0/v25/source/src/wuji_mjlab/tasks/single_hand_tracking/mdp/s0_mixed.py` | Full/object reference masking · SHA `00c151ca3465` |
| `s2/dexharness/cap/s0_interval.py` | Overnight implementation · SHA `7fd14aad383c` |
| `s2/dexharness/cap/learning.py` | Overnight implementation · SHA `821d88de2dcf` |
| `handson_bridge/s0_interval.py` | Overnight implementation · SHA `8901e86ee6a7` |
| `handson_bridge/s0_geometry.py` | Overnight implementation · SHA `6d73e10b671d` |
| `handson_bridge/skill_server.py` | Overnight implementation · SHA `06f360060c1d` |
| `handson_bridge/skill_wire.py` | Overnight implementation · SHA `8abd2843a842` |
| `handson_bridge/s0_physics.py` | Overnight implementation · SHA `835928da09dc` |
| `s2/dexharness/cap/adapters/wire_codec.py` | Overnight implementation · SHA `24b65be5becf` |
| `handson_bridge/simulator_perception.py` | Overnight implementation · SHA `df57f12ad561` |
| `s2/dexharness/cap/providers/simulator.py` | Overnight implementation · SHA `e15dcf36969d` |
| `s2/dexharness/cap/providers/collision.py` | Overnight implementation · SHA `3e03f7d9a6ed` |
| `s2/dexharness/cap/providers/planner.py` | Overnight implementation · SHA `31b59e5ef82a` |
| `s2/dexharness/cap/runtime.py` | Overnight implementation · SHA `f4ed3a8826d9` |
| `s2/dexharness/cap/registry.py` | Overnight implementation · SHA `976339db56b5` |
| `s2/dexharness/cap/run.py` | Overnight implementation · SHA `948e66b12b9f` |
| `s2/dexharness/cap/geometry.py` | Overnight implementation · SHA `efcabcdc3df6` |
| `s2/dexharness/cap/providers/ik.py` | Overnight implementation · SHA `92fa43d60c9d` |
| `s2/dexharness/cap/providers/world.py` | Overnight implementation · SHA `b89726d53182` |
| `s2/dexharness/cap/providers/perception.py` | Overnight implementation · SHA `ffb4ba6a1362` |
| `s2/dexharness/cap/adapters/rig.py` | Overnight implementation · SHA `e042c4866097` |
| `s2/dexharness/cap/agent/session.py` | Overnight implementation · SHA `25e2372068b1` |
| `s2/dexharness/cap/tools/slots.py` | Overnight implementation · SHA `cd2a9cc53ee9` |
| `s2/dexharness/cap/tests/test_s0_entry_travel.py` | Overnight implementation · SHA `1737cd469a42` |
