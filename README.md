# 票务页面监控提醒工具 SOP

这是一个合规的 Python 票务页面监控提醒工具。

它支持自定义监控多个票务页面，例如 12306、演出购票页、展会预约页或其他公开网页。

> 重要说明：本项目不会自动抢票、不会自动登录、不会绕过验证码、不会自动下单或付款。它只做公开页面内容监控和本地提醒，发现疑似有票后由用户手动进入官方页面购票。

## 1. 功能说明

- 支持自定义多个站点
- 支持关键词监控
- 支持 CSS 选择器精确提取页面区域
- 支持排除关键词
- 支持控制轮询间隔
- 支持发现目标后自动打开浏览器
- 支持把监控结果保存为 CSV 日志

## 2. 安装依赖

建议使用 Python 3.9+。

```bash
pip install -r requirements.txt
```

## 3. 准备配置文件

复制示例配置：

```bash
cp ticket_sites.example.json ticket_sites.json
```

编辑 `ticket_sites.json`：

```json
{
  "sites": [
    {
      "name": "示例票务页面",
      "url": "https://example.com/tickets",
      "css_selector": "body",
      "available_keywords": ["有票", "立即购买"],
      "sold_out_keywords": ["售罄", "无票"],
      "open_when_available": true
    }
  ]
}
```

字段说明：

| 字段 | 说明 |
|---|---|
| `name` | 站点名称，自定义 |
| `url` | 要监控的页面地址 |
| `css_selector` | 要检查的页面区域，默认可用 `body` |
| `available_keywords` | 命中任意一个关键词即认为可能有票 |
| `sold_out_keywords` | 用于判断售罄/无票状态的关键词 |
| `open_when_available` | 命中后是否自动打开浏览器 |

## 4. 运行监控

```bash
python ticket_monitor.py --config ticket_sites.json
```

指定输出日志：

```bash
python ticket_monitor.py --config ticket_sites.json --output monitor_log.csv
```

只运行一轮检查：

```bash
python ticket_monitor.py --config ticket_sites.json --once
```

## 5. 配置示例

### 5.1 普通网页关键词监控

```json
{
  "name": "普通票务页",
  "url": "https://example.com/ticket",
  "css_selector": "body",
  "available_keywords": ["立即购买", "可购买", "有票"],
  "sold_out_keywords": ["售罄", "无票"],
  "open_when_available": true
}
```

### 5.2 只监控页面某个区域

如果票务状态只在某个按钮或区域里，可以使用 CSS 选择器：

```json
{
  "name": "按钮区域监控",
  "url": "https://example.com/detail/123",
  "css_selector": ".buy-button,.ticket-status",
  "available_keywords": ["购买", "预约", "提交"],
  "sold_out_keywords": ["售罄", "暂不可售"],
  "open_when_available": true
}
```

## 6. 输出结果

脚本会在终端显示每次检查结果，并把结果写入 CSV：

```text
checked_at,site_name,status,matched_keyword,url,excerpt
```

字段说明：

| 字段 | 说明 |
|---|---|
| `checked_at` | 检查时间 |
| `site_name` | 站点名称 |
| `url` | 页面地址 |
| `status` | `available`、`sold_out`、`unknown` 或 `error` |
| `matched_keyword` | 命中的关键词 |
| `excerpt` | 页面片段 |

## 7. 合规使用建议

- 不要高频请求，建议间隔 60 秒以上
- 不要绕过验证码、登录、排队或风控机制
- 不要自动下单、自动付款
- 优先使用官方提供的通知、候补、预约功能
- 遵守目标网站服务条款和当地法律法规

## 8. 文件说明

```text
ticket_monitor.py           主程序
ticket_sites.example.json   示例配置
requirements.txt            Python 依赖
README.md                   使用 SOP
```

## 9. 文档

- [Oracle ERP FA 功能模块与业务流程说明](docs/oracle-erp-fa-function-process-guide.md)
