import argparse
import csv
import json
import logging
import os
import re
import sys
import time
import webbrowser
from dataclasses import dataclass
from datetime import datetime
from typing import Iterable, List, Optional
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup


DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0 Safari/537.36"
    ),
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
}


@dataclass
class TicketSite:
    name: str
    url: str
    available_keywords: List[str]
    sold_out_keywords: List[str]
    css_selector: Optional[str] = None
    open_when_available: bool = False


@dataclass
class CheckResult:
    site_name: str
    url: str
    status: str
    matched_keyword: str
    checked_at: str
    excerpt: str


def load_sites(config_path: str) -> List[TicketSite]:
    with open(config_path, "r", encoding="utf-8") as f:
        raw_config = json.load(f)

    sites = []
    for item in raw_config.get("sites", []):
        if item.get("enabled", True) is False:
            continue

        sites.append(
            TicketSite(
                name=item["name"],
                url=item["url"],
                available_keywords=item.get("available_keywords", []),
                sold_out_keywords=item.get("sold_out_keywords", []),
                css_selector=item.get("css_selector"),
                open_when_available=item.get("open_when_available", False),
            )
        )

    if not sites:
        raise ValueError("配置文件中没有 sites 配置")

    return sites


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def fetch_page_text(site: TicketSite, timeout: int = 15) -> str:
    response = requests.get(site.url, headers=DEFAULT_HEADERS, timeout=timeout)
    response.raise_for_status()
    response.encoding = response.apparent_encoding

    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    if site.css_selector:
        nodes = soup.select(site.css_selector)
        return normalize_text(" ".join(node.get_text(" ", strip=True) for node in nodes))

    return normalize_text(soup.get_text(" ", strip=True))


def find_first_keyword(text: str, keywords: Iterable[str]) -> str:
    lower_text = text.lower()
    for keyword in keywords:
        if keyword.lower() in lower_text:
            return keyword
    return ""


def make_excerpt(text: str, keyword: str, size: int = 80) -> str:
    if not text:
        return ""

    if not keyword:
        return text[: size * 2]

    index = text.lower().find(keyword.lower())
    if index < 0:
        return text[: size * 2]

    start = max(0, index - size)
    end = min(len(text), index + len(keyword) + size)
    return text[start:end]


def check_site(site: TicketSite) -> CheckResult:
    checked_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        text = fetch_page_text(site)
    except Exception as exc:
        return CheckResult(
            site_name=site.name,
            url=site.url,
            status="error",
            matched_keyword="",
            checked_at=checked_at,
            excerpt=f"请求失败：{exc}",
        )

    available_keyword = find_first_keyword(text, site.available_keywords)
    sold_out_keyword = find_first_keyword(text, site.sold_out_keywords)

    if available_keyword:
        status = "available"
        matched_keyword = available_keyword
    elif sold_out_keyword:
        status = "sold_out"
        matched_keyword = sold_out_keyword
    else:
        status = "unknown"
        matched_keyword = ""

    return CheckResult(
        site_name=site.name,
        url=site.url,
        status=status,
        matched_keyword=matched_keyword,
        checked_at=checked_at,
        excerpt=make_excerpt(text, matched_keyword),
    )


def append_result_csv(result: CheckResult, output_path: str) -> None:
    file_exists = os.path.exists(output_path)

    with open(output_path, "a", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "checked_at",
                "site_name",
                "status",
                "matched_keyword",
                "url",
                "excerpt",
            ],
        )

        if not file_exists:
            writer.writeheader()

        writer.writerow(
            {
                "checked_at": result.checked_at,
                "site_name": result.site_name,
                "status": result.status,
                "matched_keyword": result.matched_keyword,
                "url": result.url,
                "excerpt": result.excerpt,
            }
        )


def notify(result: CheckResult, open_browser: bool) -> None:
    print("\n" + "=" * 80)
    print("发现疑似有票/可购买信息，请前往官方页面手动确认")
    print(f"站点：{result.site_name}")
    print(f"状态：{result.status}")
    print(f"关键词：{result.matched_keyword}")
    print(f"链接：{result.url}")
    print(f"时间：{result.checked_at}")
    print("=" * 80 + "\n")

    if open_browser:
        webbrowser.open(result.url)


def validate_config_safety(sites: List[TicketSite], interval: int) -> None:
    if interval < 30:
        raise ValueError("轮询间隔不能小于 30 秒，请避免高频请求影响票务平台")

    for site in sites:
        parsed = urlparse(site.url)
        if parsed.scheme not in {"http", "https"}:
            raise ValueError(f"{site.name} 的 URL 协议不合法：{site.url}")


def run_once(sites: List[TicketSite], output_path: str, open_browser: bool) -> None:
    for site in sites:
        result = check_site(site)
        append_result_csv(result, output_path)

        logging.info(
            "[%s] %s status=%s keyword=%s",
            result.checked_at,
            result.site_name,
            result.status,
            result.matched_keyword or "-",
        )

        should_open = open_browser or site.open_when_available
        if result.status == "available":
            notify(result, should_open)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="合规票务监控提醒工具：发现关键词后提醒并打开官方页面，不自动下单。"
    )
    parser.add_argument(
        "-c",
        "--config",
        default="ticket_sites.example.json",
        help="站点配置文件路径，默认 ticket_sites.example.json",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="ticket_monitor_results.csv",
        help="监控结果 CSV 文件，默认 ticket_monitor_results.csv，可用 Excel 打开",
    )
    parser.add_argument(
        "-i",
        "--interval",
        type=int,
        default=60,
        help="循环监控间隔秒数，不能小于 30，默认 60",
    )
    parser.add_argument(
        "--once",
        action="store_true",
        help="只检查一次，不循环",
    )
    parser.add_argument(
        "--open-browser",
        action="store_true",
        help="发现 available 时自动打开官方页面，仍需人工购票",
    )
    return parser.parse_args()


def main() -> int:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    args = parse_args()

    try:
        sites = load_sites(args.config)
        validate_config_safety(sites, args.interval)
    except Exception as exc:
        logging.error("初始化失败：%s", exc)
        return 1

    if args.once:
        run_once(sites, args.output, args.open_browser)
        return 0

    logging.info("开始循环监控，间隔 %s 秒。按 Ctrl+C 停止。", args.interval)
    while True:
        try:
            run_once(sites, args.output, args.open_browser)
            time.sleep(args.interval)
        except KeyboardInterrupt:
            logging.info("收到停止信号，程序退出。")
            return 0
        except Exception as exc:
            logging.exception("本轮监控异常：%s", exc)
            time.sleep(args.interval)


if __name__ == "__main__":
    sys.exit(main())
