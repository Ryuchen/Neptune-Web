# Neptune Web · 一份可离线打开的报告

[Neptune](https://github.com/Ryuchen/Neptune) 的报告视图由 Python 3.11+ 直接渲染。浏览器可以打开生成的 `index.html`，无需安装 Node.js 或启动 Web 服务。早期 React 脚手架留在 `legacy`。

## 对照 HTML 与 JSON

在递归检出的 Neptune 根目录执行

```sh
python3 neptune.py analyze tests/example.txt --events tests/events.jsonl -o reports/demo
```

- 打开 `reports/demo/index.html`，核对输入摘要、事件总数和常见目标。示例中应看到四条事件。
- 打开同目录 `report.json` 查阅完整记录。HTML 的时间线最多展示前 250 条。超过上限时，总数与可见行数会不同。

## 渲染接口

[render(report)](__init__.py) 接收 `neptune.report.v1` 对象并返回 HTML。它将 [report.css](report.css) 嵌入页面，对输入文本转义，限制脚本和外部资源。调整模板时建议同时测试长路径、含尖括号的文件名与空时间线。

离线报告仍可能包含设备名、内网地址、用户目录和域名。分享前请分别检查 HTML 与 JSON 中的敏感内容。
