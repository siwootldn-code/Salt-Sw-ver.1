"""
Salt Sw ver.1 - 텍스트 정리 도구

성적서·엑셀·화면에 표기되는 자유 입력 텍스트(재질 등)를 다듬는다.
빈 괄호("SUS304 ()")나 빈 대괄호처럼, 안에 아무 설명이 없는데 껍데기만 남은
표기를 없애서 결과물에 빈 괄호가 찍히지 않게 한다.
"""

import re

# 안이 비어 있는 괄호 묶음: (), ( ), [], {}, （）
_EMPTY_BRACKETS = re.compile(r"[\(\[]\s*[\)\]]|[\(\[]\s*[\]\)]|\{\s*\}|（\s*）")


def strip_empty_brackets(text: str) -> str:
    """빈 괄호만 제거한다. 예: 'SUS304 ()' -> 'SUS304'"""
    if not text:
        return text or ""
    cleaned = _EMPTY_BRACKETS.sub("", str(text))
    cleaned = re.sub(r"[ \t]{2,}", " ", cleaned)
    cleaned = re.sub(r"\s+([,;])", r"\1", cleaned)
    return cleaned.strip()


def clean_label_text(text: str, default: str = "") -> str:
    """표기용 텍스트 정리: 빈 괄호 제거 + 앞뒤 공백 정리"""
    cleaned = strip_empty_brackets(text)
    return cleaned if cleaned else default
