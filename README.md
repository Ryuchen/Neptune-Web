# Neptune-Web

[Neptune](https://github.com/Ryuchen/Neptune/tree/python3) 的 Python 3.11+ 离线报告视图，部署在 `web/`。原始 React 脚手架保留在 `master`。

`render(report)` 接收 `neptune.report.v1` 数据并返回 HTML。报告内嵌本地样式表，转义动态文本，禁用脚本和外部资源。事件时间线最多展示前 250 条，完整记录在同目录的 `report.json`。

在主仓库执行 `python3 neptune.py analyze tests/example.txt --events tests/events.jsonl -o reports/demo`，使用浏览器打开 `reports/demo/index.html`。不需要 Node.js 或常驻服务器。
