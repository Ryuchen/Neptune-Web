"""Neptune offline reporting. No external resources, scripts or HTML input."""

from html import escape
from pathlib import Path

LABELS = {
    "file": "文件写入",
    "delete": "文件删除",
    "network": "网络连接",
    "registry": "注册表",
    "dns": "DNS 查询",
    "process": "进程创建",
    "other": "其他事件",
}
LIMIT = 250


def text(value):
    return escape(str(value), quote=True)


def rows(items):
    return "".join(
        "<tr>" + "".join(f"<td>{text(v)}</td>" for v in item) + "</tr>" for item in items
    )


def render(report):
    sample = report["sample"]
    data = report["analysis"]
    summary = report["summary"]
    style = Path(__file__).with_name("report.css").read_text(encoding="utf-8")
    top = rows((LABELS[r["kind"]], r["target"], r["count"]) for r in summary["top_targets"])
    events = rows(
        (r["utc"], r["event_id"], LABELS[r["kind"]], r["image"] or "—", r["target"] or "—")
        for r in data["timeline"][:LIMIT]
    )
    bars = "".join(
        f'<div class="bar"><span>{text(LABELS[k])}</span><meter min="0" max="{int(data["total"])}" value="{int(n)}"></meter><b>{int(n)}</b></div>'
        for k, n in data["counts"].items()
    )
    notes = "".join(f"<li>{text(item)}</li>" for item in summary["notes"])
    period = " — ".join(text(value) for value in (data["start"], data["end"]) if value)
    top_table = event_table = ""
    if top:
        top_table = f"""<section><h2>高频目标</h2><table><thead><tr><th>类型</th><th>目标</th>
<th>次数</th></tr></thead><tbody>{top}</tbody></table></section>"""
    if events:
        shown = min(LIMIT, len(data["timeline"]))
        event_table = f"""<section><h2>事件时间线</h2><p>{period}</p>
<p>显示前 {shown} 条，完整记录见 JSON。</p><table><thead><tr>
<th>UTC</th><th>ID</th><th>类型</th><th>进程</th><th>目标</th></tr></thead>
<tbody>{events}</tbody></table></section>"""
    return f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Neptune · {text(sample["name"])}</title><style>{style}</style></head>
<body><main><header><span class="logo">♆</span><strong>NEPTUNE</strong><small>OFFLINE REPORT</small></header>
<section class="hero"><small>文件指纹</small><h1>{text(sample["name"])}</h1>
<p>{int(sample["bytes"]):,} 字节 · 文件头 {text(sample["magic"])}</p>
<code>SHA-256　{text(sample["sha256"])}</code></section>
<div class="split"><section><small>事件分布</small><h2>{int(data["total"]):,} 条记录</h2>
{bars or "<p>没有可展示的事件。</p>"}</section>
<section><small>核对提示</small><ul>{notes or "<li>当前检查未发现格式问题。</li>"}</ul>
<p>事件来自导入的日志。日志中的行为未必由这个文件引起。文件头与扩展名检查不能判定文件是否安全。</p></section></div>
{top_table}
{event_table}
<footer>NEPTUNE　/　{text(report["schema"])}　·　仅供本地分析</footer></main></body></html>"""
