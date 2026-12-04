"""
시험 모드별 강도 명칭 (인장강도 / 압축강도 / 굽힘강도 / 최대 응력) 및
빈 괄호 표기 제거, run.bat 파이썬 실행 명령 폴백 테스트
"""

import os

import openpyxl
import pytest

from core.models import DataPoint, Specimen, TestConfig, TestMode, TestResult
from core.i18n import (
    batch_strength_label, strength_key, strength_name, strength_note,
    strength_property_label, strength_symbol,
)
from core.text_utils import clean_label_text, strip_empty_brackets
from exporters.excel_exporter import ExcelExporter
from exporters.pdf_exporter import PDFExporter, _sanitize_pdf_material


def _sample(mode: TestMode, material: str = "SUS304 (압축 시편)"):
    spec = Specimen(
        specimen_id="SALT-SP-001", material=material,
        width_mm=10.0, thickness_mm=10.0, gauge_length_mm=20.0,
    )
    cfg = TestConfig(mode=mode, test_speed_mm_min=5.0)
    pts = [
        DataPoint(time_s=0.0, displacement_mm=0.0, load_n=0.0, stress_mpa=0.0, strain_pct=0.0),
        DataPoint(time_s=1.0, displacement_mm=0.5, load_n=9000.0, stress_mpa=200.0, strain_pct=1.0),
        DataPoint(time_s=2.0, displacement_mm=1.0, load_n=12000.0, stress_mpa=280.0, strain_pct=3.0),
    ]
    res = TestResult(
        test_mode=mode, specimen_id=spec.specimen_id, material=spec.material,
        area_mm2=100.0, gauge_length_mm=20.0,
        peak_load_n=12000.0, peak_stress_mpa=280.5,
        yield_stress_mpa=230.0, elastic_modulus_gpa=193.0, elongation_pct=12.3,
    )
    return spec, cfg, res, pts


# ---------------------------------------------------------------------------
# 모드별 강도 명칭
# ---------------------------------------------------------------------------
def test_strength_names_and_symbols_by_mode():
    assert strength_name(TestMode.TENSILE, "KO") == "인장강도"
    assert strength_name(TestMode.COMPRESSION, "KO") == "압축강도"
    assert strength_name(TestMode.BENDING, "KO") == "굽힘강도"
    assert strength_name(TestMode.HOLDING, "KO") == "최대 응력"

    assert strength_name(TestMode.TENSILE, "EN") == "Tensile Strength"
    assert strength_name(TestMode.COMPRESSION, "EN") == "Compressive Strength"
    assert strength_name(TestMode.BENDING, "EN") == "Flexural Strength"
    assert strength_name(TestMode.HOLDING, "EN") == "Peak Stress"

    assert strength_symbol(TestMode.TENSILE) == "UTS"
    assert strength_symbol(TestMode.COMPRESSION) == "UCS"
    assert strength_symbol(TestMode.BENDING) == "UFS"
    assert strength_symbol(TestMode.HOLDING) == "Peak"
    assert strength_symbol(TestMode.SEQUENCE) == "Peak"


def test_strength_key_accepts_strings_and_none():
    assert strength_key("COMPRESSION") == "COMPRESSION"
    assert strength_key("압축 시험 (Compression)") == "COMPRESSION"
    assert strength_key("인장 시험 (Tensile)") == "TENSILE"
    assert strength_key("굽힘 시험 (Bending)") == "BENDING"
    assert strength_key(None) == "PEAK"
    assert strength_key("알 수 없는 모드") == "PEAK"


def test_strength_property_label_format():
    assert strength_property_label(TestMode.COMPRESSION, "KO") == "압축강도 (UCS, MPa)"
    assert strength_property_label(TestMode.TENSILE, "EN") == "Tensile Strength (UTS, MPa)"
    # 유지·시퀀스는 고유 기호가 없으므로 기호 없이 표기
    assert strength_property_label(TestMode.HOLDING, "KO") == "최대 응력 (MPa)"
    assert strength_property_label(TestMode.BENDING, "KO", with_symbol=False) == "굽힘강도 (MPa)"


def test_strength_note_by_mode():
    assert strength_note(TestMode.COMPRESSION, "EN") == "Ultimate Compressive Stress"
    assert "인장" in strength_note(TestMode.TENSILE, "KO")


def test_batch_strength_label():
    assert batch_strength_label([TestMode.COMPRESSION, TestMode.COMPRESSION], "KO") == "압축강도 (UCS, MPa)"
    assert batch_strength_label([TestMode.COMPRESSION], "KO", style="short") == "압축강도 (MPa)"
    assert batch_strength_label([TestMode.COMPRESSION], "EN", style="symbol") == "UCS (MPa)"
    # 모드가 섞이면 특정 모드 명칭을 쓰지 않는다
    mixed = batch_strength_label([TestMode.TENSILE, TestMode.COMPRESSION], "KO")
    assert mixed == "강도 (MPa)"


# ---------------------------------------------------------------------------
# 빈 괄호 제거
# ---------------------------------------------------------------------------
def test_strip_empty_brackets():
    assert strip_empty_brackets("SUS304 ()") == "SUS304"
    assert strip_empty_brackets("SUS304 ( )") == "SUS304"
    assert strip_empty_brackets("SUS304 [ ]") == "SUS304"
    assert strip_empty_brackets("SUS304") == "SUS304"
    assert strip_empty_brackets("SS400 (일반구조용 강재)") == "SS400 (일반구조용 강재)"
    assert strip_empty_brackets("") == ""
    assert clean_label_text("SUS304 ()", "-") == "SUS304"
    assert clean_label_text("()", "-") == "-"


def test_pdf_material_sanitizer_drops_korean_parenthesis_only():
    assert _sanitize_pdf_material("SUS304 ()") == "SUS304"
    assert _sanitize_pdf_material("SUS304 (압축 시편)") == "SUS304"
    assert _sanitize_pdf_material("SS400 (일반구조용 강재)") == "SS400"
    assert _sanitize_pdf_material("SUS304 (ASTM A276)") == "SUS304 (ASTM A276)"
    assert _sanitize_pdf_material("") == "N/A"


# ---------------------------------------------------------------------------
# 엑셀 성적서
# ---------------------------------------------------------------------------
@pytest.mark.parametrize("mode,ko,en,symbol", [
    (TestMode.TENSILE, "인장강도", "Tensile Strength", "UTS"),
    (TestMode.COMPRESSION, "압축강도", "Compressive Strength", "UCS"),
    (TestMode.BENDING, "굽힘강도", "Flexural Strength", "UFS"),
    (TestMode.HOLDING, "최대 응력", "Peak Stress", "Peak"),
])
def test_excel_property_row_uses_mode_label(tmp_path, mode, ko, en, symbol):
    spec, cfg, res, pts = _sample(mode)
    path = str(tmp_path / f"{mode.name}.xlsx")
    ExcelExporter.export(path, spec, cfg, res, pts)

    ws = openpyxl.load_workbook(path).active
    cells = [str(c.value) for row in ws.iter_rows() for c in row if c.value is not None]

    assert f"{ko} ({en})" in cells
    assert "인장/압축 강도 (Peak Stress)" not in cells
    assert symbol in cells
    # 시편 재질에 빈 괄호가 남지 않고 재질명은 그대로 남는다
    assert "SUS304 ()" not in cells
    assert any(str(v).strip().startswith("SUS304") for v in cells)


def test_excel_material_never_renders_empty_parenthesis(tmp_path):
    spec, cfg, res, pts = _sample(TestMode.COMPRESSION, material="SUS304 ()")
    path = str(tmp_path / "material.xlsx")
    ExcelExporter.export(path, spec, cfg, res, pts)

    ws = openpyxl.load_workbook(path).active
    cells = [str(c.value) for row in ws.iter_rows() for c in row if c.value is not None]
    assert "SUS304 ()" not in cells
    assert "SUS304" in cells


# ---------------------------------------------------------------------------
# PDF 성적서
# ---------------------------------------------------------------------------
def _pdf_text(path: str) -> str:
    pypdf = pytest.importorskip("pypdf", reason="PDF 본문 검증에는 pypdf가 필요합니다")
    reader = pypdf.PdfReader(path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


@pytest.mark.parametrize("mode,name,symbol", [
    (TestMode.TENSILE, "Tensile Strength", "UTS"),
    (TestMode.COMPRESSION, "Compressive Strength", "UCS"),
    (TestMode.BENDING, "Flexural Strength", "UFS"),
    (TestMode.HOLDING, "Peak Stress", "Peak"),
])
def test_pdf_report_uses_mode_strength_label(tmp_path, mode, name, symbol):
    spec, cfg, res, pts = _sample(mode)
    path = str(tmp_path / f"{mode.name}.pdf")
    PDFExporter.export(path, spec, cfg, res, pts)
    text = _pdf_text(path)

    assert name in text
    assert "Tensile / Compressive Strength" not in text
    # 곡선 최대점 표기도 모드별 기호를 쓴다
    assert f"{symbol}: " in text
    # 재질의 빈 괄호가 남지 않는다
    assert "SUS304" in text
    assert "SUS304 ()" not in text


def test_pdf_batch_header_and_material(tmp_path):
    from core.session import SpecimenSession

    session = SpecimenSession()
    for i in range(2):
        spec, cfg, res, pts = _sample(TestMode.COMPRESSION)
        session.add(spec, cfg, res, pts, completion_reason="완료")
    path = str(tmp_path / "batch.pdf")
    PDFExporter.export_batch(path, session.records, session.statistics(), lang="KO")
    text = _pdf_text(path)

    assert "UCS (MPa)" in text
    assert "SUS304" in text
    assert "SUS304 ()" not in text


def test_pdf_batch_header_uses_neutral_label_for_mixed_modes(tmp_path):
    from core.session import SpecimenSession

    session = SpecimenSession()
    for mode in (TestMode.TENSILE, TestMode.COMPRESSION):
        spec, cfg, res, pts = _sample(mode)
        session.add(spec, cfg, res, pts, completion_reason="완료")
    path = str(tmp_path / "batch_mixed.pdf")
    PDFExporter.export_batch(path, session.records, session.statistics(), lang="KO")
    text = _pdf_text(path)
    assert "Strength (MPa)" in text


# ---------------------------------------------------------------------------
# run.bat (Windows 실행 파일)
# ---------------------------------------------------------------------------
def test_run_bat_falls_back_to_py_launcher():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(root, "run.bat")
    content = open(path, "r", encoding="utf-8").read()

    assert "PY_CMD" in content
    assert "py -3 -c" in content          # py 런처 탐지
    assert "%PY_CMD% -m pip install -r requirements.txt" in content
    assert "%PY_CMD% main.py" in content
    assert "pause" in content             # 오류 시 창이 바로 닫히지 않게
    # python이 반드시 먼저 시도되어야 한다
    assert content.index("python -c") < content.index("py -3 -c")
