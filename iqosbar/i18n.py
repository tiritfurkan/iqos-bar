"""Small built-in localization table for IQOS Bar."""

from __future__ import annotations

import locale
import os


_ZH = {
    "today": "今天",
    "today_sticks": "今天：{count} 支",
    "collecting": "正在收集数据…",
    "today_collecting": "今天：正在收集数据…",
    "no_device": "尚未检测到设备",
    "battery": "电量",
    "battery_value": "电量：{value}%",
    "battery_mv": "电量：{value} mV",
    "lifetime": "累计",
    "lifetime_sticks_puffs": "累计：{sticks} 支烟弹，{puffs} 口",
    "last_days": "最近 {days} 天",
    "device_not_connected": "设备未连接",
    "plug_usb": "请通过 USB 连接设备以读取电量",
    "open_chart": "打开统计图…",
    "refresh": "立即刷新",
    "quit": "退出",
    "unknown_device": "未知设备",
    "today_sticks_chart": "今日（支）",
    "daily_avg": "每日平均",
    "lifetime_sticks": "累计支数",
    "lifetime_puffs": "累计口数",
    "puffs_per_stick": "口数 / 支",
    "sticks_per_day": "每日支数",
    "puffs_per_day": "每日口数",
    "daily_use": "IQOS 每日使用",
    "plug_tracking": "请连接设备以开始记录。",
    "chart_lead": "按设备分别统计，数据来自每次连接时记录的累计计数。浅色标记表示数据不足的日期——随着使用会逐步补全。",
    "chart_footer": "所有数据仅保存在本机",
    "model": "型号",
    "serial": "序列号",
    "temperature": "温度",
    "usage": "使用时长",
}

_EN = {
    "today": "Today",
    "today_sticks": "Today: {count} sticks",
    "collecting": "collecting data…",
    "today_collecting": "Today: collecting data…",
    "no_device": "No device yet",
    "battery": "Battery",
    "battery_value": "Battery: {value}%",
    "battery_mv": "Battery: {value} mV",
    "lifetime": "Lifetime",
    "lifetime_sticks_puffs": "Lifetime: {sticks} sticks, {puffs} puffs",
    "last_days": "Last {days}d",
    "device_not_connected": "Device not connected",
    "plug_usb": "Plug in over USB to read battery",
    "open_chart": "Open chart…",
    "refresh": "Refresh now",
    "quit": "Quit",
    "unknown_device": "Unknown device",
    "today_sticks_chart": "today (sticks)",
    "daily_avg": "daily avg",
    "lifetime_sticks": "lifetime sticks",
    "lifetime_puffs": "lifetime puffs",
    "puffs_per_stick": "puffs / stick",
    "sticks_per_day": "STICKS PER DAY",
    "puffs_per_day": "PUFFS PER DAY",
    "daily_use": "IQOS daily use",
    "plug_tracking": "Plug in a device to start tracking.",
    "chart_lead": "Per-device, derived from lifetime counters logged on each plug-in. Faint marks are days without enough data yet — the chart fills in as you use it.",
    "chart_footer": "IQOS Bar · all data stays on this Mac",
    "model": "Model",
    "serial": "Serial",
    "temperature": "Temp",
    "usage": "Usage",
}


def language() -> str:
    override = os.getenv("IQOSBAR_LANG", "").strip().lower()
    if override:
        return "zh-CN" if override.startswith("zh") else "en"
    try:
        values = (locale.getlocale()[0] or "", locale.getdefaultlocale()[0] or "")
    except Exception:
        values = ("", "")
    return "zh-CN" if any(v.lower().startswith("zh") for v in values if v) else "en"


_TABLE = _ZH if language() == "zh-CN" else _EN


def t(key: str, **values: object) -> str:
    text = _TABLE.get(key, _EN.get(key, key))
    return text.format(**values) if values else text


def html_lang() -> str:
    return language()
