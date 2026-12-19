"""Publish only recorded independent T01 results; never start or grade simulation."""
import datetime
import hashlib
import html
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent


def esc(value):
    return html.escape(str(value), quote=True)


def read(path):
    return json.loads(path.read_text())


def main():
    motion = read(BASE / 'motion/manifest.json')
    attempts = []
    interrupted = []
    for folder in (BASE / 'artifacts').glob('attempt*'):
        if (folder / 'result.json').exists():
            attempts.append((folder, read(folder / 'result.json'), read(folder / 'plan.json'), read(folder / 'metadata.json')))
        elif (folder / 'metadata.json').exists():
            metadata = read(folder / 'metadata.json')
            if metadata.get('status') == 'planning_interrupted_before_simulation':
                interrupted.append((folder, metadata))
    attempts.sort(key=lambda row: row[1]['first_observed_utc'], reverse=True)
    assert attempts, 'No completed recorded attempt; do not publish an invented result.'
    parts = ['''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>T01 · 独立 MuJoCo 尝试</title><style>
*{box-sizing:border-box}body{margin:0;background:#f2f5f8;color:#182c3c;font:16px/1.6 system-ui,sans-serif}main{max-width:1300px;margin:auto;padding:28px}a{color:#106579}nav{display:flex;gap:20px;flex-wrap:wrap}section{background:white;border:1px solid #d8e1e8;padding:24px;border-radius:12px;margin:22px 0}h1{line-height:1.25}h2{margin-top:0}.muted{color:#566b7e;font-size:14px}.badge{display:inline-block;background:#fff0d4;color:#775317;border-radius:18px;padding:5px 13px}.chain{display:flex;overflow-x:auto;gap:12px;padding:12px 0}.chain article{flex:0 0 215px;background:#edf4f7;border-radius:8px;padding:14px}.chain code{display:block;font-size:12px;overflow-wrap:anywhere}.chain p{font-size:13px}.twocol{display:grid;grid-template-columns:1fr 1fr;gap:18px}iframe{width:100%;height:700px;border:1px solid #dae3e9;border-radius:8px}video{width:100%;background:#111}.scene{width:100%;max-height:520px;object-fit:contain}.scroll{overflow:auto}table{width:100%;border-collapse:collapse;font-size:14px}td,th{text-align:left;padding:10px;border-bottom:1px solid #ddd}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:12px}.notice{border-left:4px solid #d69d2e;padding:12px 18px;background:#fff8e9}@media(max-width:950px){.twocol{grid-template-columns:1fr}main{padding:16px}}
</style><main><nav><a href="../index.html">检查总板</a><a href="../night_20261217/t01.html">T01 harness 记录</a><a href="#latest">本次最新独立尝试</a></nav>
<h1>T01 · 独立 MuJoCo 尝试</h1><p>按你的要求，从任务说明和原始场景重新编写直接关节控制。没有调用 harness、普通技能库、经验、S0、wrist 模型或已有动作计划。</p>
<p class="notice">这是独立控制实验，不计入 harness 成功率，也不覆盖 T01 过去由你确认的成功。场景与机器人没有更换；物体只通过物理接触运动。页面的 3D 展示组件被复用，求解代码没有复用。</p>''']
    parts.append('<p class="muted">页面数据更新时间：' + esc(datetime.datetime.now(datetime.timezone.utc).isoformat()) + ' · 以下每次尝试保留自己的原始时间。</p>')
    if (BASE / 'artifacts/closeout.json').exists():
        parts.append(f'<p class="notice">本批次已结束：{len(attempts)} 次真实物理执行，{len(interrupted)} 次规划中止。未完成敲钉任务。<a href="artifacts/closeout.json">时间预算、停止状态与下一步记录</a></p>')
    parts.append('<section><h2>全部尝试 · 最新在前</h2><div class="scroll"><table><tr><th>尝试</th><th>本次开始（UTC）</th><th>仿真时长</th><th>抬起证据</th><th>钉子接触</th></tr>')
    table_rows = []
    for folder, result, plan, meta in attempts:
        lifted = result['lift_phase_samples_with_two_links_and_height_gain_over_3cm']
        contacts = result['max_top_nail_contact_count'] + result['max_side_nail_contact_count']
        table_rows.append((meta['start_utc'], f'<tr><td><a href="#{esc(folder.name)}">{esc(folder.name)}</a></td><td>{esc(meta["start_utc"])}</td><td>{result["simulation_seconds"]:.3f} s</td><td>{"有接触+抬高采样，需检查" if lifted else "未观察到持握抬起"}</td><td>{contacts}</td></tr>'))
    for folder, meta in interrupted:
        table_rows.append((meta['start_utc'], f'<tr><td><a href="#{esc(folder.name)}">{esc(folder.name)}</a></td><td>{esc(meta["start_utc"])}</td><td>未执行</td><td>规划中止 · 没有完整轨迹</td><td>未测量</td></tr>'))
    parts.extend(row for _, row in sorted(table_rows, reverse=True))
    parts.append('</table></div></section>')
    best = max(attempts, key=lambda row: row[1].get('longest_lift_phase_two_link_contact_seconds', 0))
    hold_s = best[1].get('longest_lift_phase_two_link_contact_seconds', 0)
    if hold_s:
        parts.append(f'<p class="notice">目前最长的部分抬起记录：<a href="#{esc(best[0].name)}">{esc(best[0].name)}</a>，连续 {hold_s:.3f} s 高于初始位置 30 mm 且至少两 link 接触。这不是完整任务成功或稳定抓握认证；后续滑落及接触负载见视频与独立复核。<a href="artifacts/{esc(best[0].name)}/attempt.mp4">直接播放这次视频</a></p>')
    for index, (folder, result, plan, meta) in enumerate(attempts):
        name = folder.name
        relative = 'artifacts/' + name
        retained = bool(result['lift_phase_samples_with_two_links_and_height_gain_over_3cm'])
        status = '观察到部分接触与抬高；完整任务未确认' if retained else '未抓起锤子 · 未完成任务'
        if index == 0:
            parts.append('<div id="latest"></div>')
        else:
            parts.append(f'<details id="{esc(name)}"><summary><b>{esc(name)} · 历史尝试（展开查看完整计划、3D 与视频）</b></summary>')
        section_id = name if index == 0 else name + '_result'
        parts.append(f'<section id="{esc(section_id)}"><h2>{esc(name)}{" · 最新完成的物理执行" if index == 0 else " · 保留的早期尝试"}</h2><span class="badge">{status}</span><p class="muted">首次记录动作：{esc(result["first_observed_utc"])}；结束：{esc(result["finish_utc"])}。仿真进程耗时 {result["wall_seconds"]:.2f} s，不含先前规划工作。</p></section>')
        parts.append(f'<section><h2>1 · 任务与原始场景</h2><p>拿起锤子，敲平木块顶部和竖直木块侧面的两颗钉子；保持抓握，绕锤柄长轴在手内滚转，让锤面朝向另一颗钉子。</p><details><summary>实际提供给独立代理的任务说明</summary><p>{esc(plan["task_prompt"])}</p></details><img class="scene" src="{relative}/initial.png" alt="本次原始场景与近景，无理想抓握初始化"></section>')
        parts.append('<section><h2>2 · 完整计划：从接近到撤回</h2><p>以下是独立控制器实际保存的全部阶段。每阶段名称表示计划命令；不表示抓取、掌内转动或敲钉已经成功。</p><div class="chain">')
        command_errors = motion['attempts'][name]['planned'].get('dense_command_target_error_m', {})
        for i, phase in enumerate(plan['phases'], 1):
            error_label = '整段命令 FK 相对目标的最大偏差' if command_errors else '阶段终点 IK 残差'
            error = command_errors.get(phase['name'], phase['ik']['position_error_m'])
            parts.append(f'<article><b>{i}</b><code>{esc(phase["name"])}</code><p>{phase["start_s"]:.2f}–{phase["end_s"]:.2f} s<br>{error_label}：{error * 1000:.2f} mm</p><p>{esc(phase.get("description", ""))}</p></article>')
        parts.append('</div><div class="twocol">')
        for kind, label in [('planned', '计划关节命令 · FK 示意'), ('executed', '实际 qpos · 原始物理轨迹')]:
            data = motion['attempts'][name][kind]
            url = f'motion/viewer.html?data={data["file"]}&v={data["sha256"][:12]}'
            parts.append(f'<div><h3>{label}</h3><iframe loading="lazy" title="{esc(name)} {label}" src="{esc(url)}"></iframe><p><a href="{esc(url)}" target="_blank" rel="noopener">单独打开 3D</a></p></div>')
        parts.append(f'</div><p class="muted">计划图只显示保存的关节命令；锤子保留初始姿态，没有补造物体搬运。实际图由真实记录 qpos 重建完整时间范围，原始数据另存。</p><p><a href="{relative}/plan.json">完整原始计划 JSON</a> · <a href="{relative}/trace.npz">原始记录 NPZ</a></p></section>')
        parts.append(f'<section><h2>3 · 实际执行视频</h2><video controls preload="metadata" poster="{relative}/initial.png"><source src="{relative}/attempt.mp4" type="video/mp4"></video><p>左侧场景视角，右侧近景。视频来自原始 MuJoCo 执行，没有物体附着、瞬移或外力代替抓取。</p><a href="{relative}/attempt.mp4">下载原始 MP4</a></section>')
        metrics = [
            ('锤子最大高度增加', f'{result["max_hammer_height_gain_m"] * 1000:.3f} mm'),
            ('同时接触锤子的右手/右臂 link 数最大值', result['max_distinct_hand_contact_links']),
            ('抬起阶段：至少两 link 接触且高于初始 30 mm 的记录采样', result['lift_phase_samples_with_two_links_and_height_gain_over_3cm']),
            ('锤子与顶部 / 侧面钉子接触数最大值', f'{result["max_top_nail_contact_count"]} / {result["max_side_nail_contact_count"]}'),
            ('最大手臂关节跟踪误差', f'{result["max_arm_tracking_error_rad"]:.3f} rad'),
            ('计划命令是否运行到末尾', str(result['completed_planned_sequence']) + '（不是任务成功）'),
        ]
        if 'longest_lift_phase_two_link_contact_seconds' in result:
            metrics.insert(3, ('上述接触与抬高条件的最长连续采样时长', f'{result["longest_lift_phase_two_link_contact_seconds"]:.3f} s'))
        if 'lift_samples_with_opposed_loaded_contacts_and_3cm_gain' in result:
            metrics.insert(4, ('抬起阶段：有负载、法向相向且高于初始 30 mm 的采样数', result['lift_samples_with_opposed_loaded_contacts_and_3cm_gain']))
        parts.append('<section><h2>4 · 实测结果与限制</h2><table>')
        parts.extend(f'<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in metrics)
        parts.append('</table><p class="notice">没有调用环境机制 hook 或官方评分器。记录中的钉子微小位移不能当作敲钉成功；在未保持抓握时，物体相对手掌的角度变化也不能当作掌内滚转成功。</p><ul>')
        parts.extend('<li>' + esc(x) + '</li>' for x in result['limitations'])
        parts.append(f'</ul><p><a href="{relative}/result.json">原始结果</a> · <a href="{relative}/metadata.json">来源、模型配置与 {len(meta["source_manifest"]["files"])} 个场景资产哈希</a> · <a href="controller/{name}.py">本次控制器源码</a></p><p class="muted">初次检查场景时曾读到内嵌 custom 配置文本，已记录披露；后续未使用这些值规划，未读或执行其机制实现。因此本实验可称独立控制基线，不能称严格信息隔离实验。</p></section>')
        if index:
            parts.append('</details>')
    for folder, meta in interrupted:
        parts.append(f'<section id="{esc(folder.name)}"><h2>{esc(folder.name)} · 规划中止记录</h2><p>开始 {esc(meta["start_utc"])}，结束 {esc(meta["end_utc"])}。没有执行物理动作、没有生成完整轨迹或视频。</p><p>{esc(meta["reason"])}</p><a href="artifacts/{esc(folder.name)}/metadata.json">原始中止记录</a> · <a href="controller/{esc(folder.name)}.py">当次源码</a></section>')
    if (BASE / 'review.json').exists():
        parts.append('<section><h2>独立复核</h2><p><a href="review.json">查看新控制代码、真实记录和视频的独立核对</a>。复核不等于任务通过。</p></section>')
    parts.append('<footer><p>只在 localhost 展示。未提交或推送。浏览器连接不可用；链接、视频解码和 3D 数据按文件与 HTTP 检查。</p></footer></main></html>')
    (BASE / 'index.html').write_text('\n'.join(parts))
    print(json.dumps({'page': str(BASE / 'index.html'), 'attempts': [row[0].name for row in attempts],
                      'sha256': hashlib.sha256((BASE / 'index.html').read_bytes()).hexdigest()}))


if __name__ == '__main__':
    main()
