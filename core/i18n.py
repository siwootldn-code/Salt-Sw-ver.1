"""
Salt Sw ver.1 - Internationalization (i18n) Module
한국어(국내 현장 작업자 최적화 쉬운 용어) 및 영문(해외/수출용 ASTM 표준 용어) 언어 팩
"""

TRANSLATIONS = {
    "KO": {
        # App Title & Tabs
        "app_title": "SALT SW VER.1 — 만능재료시험기 제어 시스템",
        "tab_dashboard": "시험 및 실시간 모니터링",
        "tab_hardware": "장비 연결 및 정밀 교정",
        "tab_preferences": "환경 설정",
        "brand_sub": "만능재료시험기 통합 제어 프로그램",
        
        # Test Modes
        "mode_title": "시험 종류 선택",
        "mode_tensile": "인장 시험",
        "mode_compression": "압축 시험",
        "mode_bending": "굽힘 시험",
        "mode_holding": "유지 시험",
        
        # Specimen
        "spec_title": "시편 정보 입력",
        "spec_id": "시편 번호:",
        "spec_mat": "재질:",
        "spec_type": "시편 형태:",
        "spec_type_flat": "판재 (납작한 시편)",
        "spec_type_round": "봉재 (둥근 환봉)",
        "spec_width": "폭 (mm):",
        "spec_dia": "직경 (mm):",
        "spec_thick": "두께 (mm):",
        "spec_l0": "표점거리 (mm):",
        "spec_auto_id": "시험 후 시편 번호 자동 증가",
        
        # Conditions
        "cond_title": "시험 조건 설정",
        "cond_speed": "시험 속도 (mm/min):",
        "cond_drop": "파단 감지 기준 (%):",
        "cond_bend_type": "굽힘 방식:",
        "cond_bend_3p": "3점 굽힘",
        "cond_bend_4p": "4점 굽힘",
        "cond_span": "지지대 간격 (지간거리, mm):",
        "cond_hold_type": "유지 제어 방식:",
        "cond_hold_load": "하중 유지 (크리프 시험)",
        "cond_hold_disp": "변위 유지 (응력 이완 시험)",
        "cond_hold_val": "목표 유지값 (N 또는 mm):",
        "cond_hold_dur": "유지 시간 (초):",
        
        # Machine Control Buttons
        "ctrl_title": "장비 조작",
        "btn_start": "시험 시작",
        "btn_stop": "비상 정지",
        "btn_origin": "원점 복귀",
        "btn_reset": "데이터 초기화",
        
        # Exports
        "export_title": "성적서 및 데이터 저장",
        "btn_excel": "엑셀 데이터 저장 (.xlsx)",
        "btn_pdf": "시험 성적서 출력 (.pdf)",
        
        # Readout Tiles
        "tile_load": "하중",
        "tile_disp": "변위 (이동거리)",
        "tile_stress": "응력",
        "tile_strain": "변형률",
        "tile_ext": "신율계 변위",
        "tile_strain_ch": "변형률 (크로스헤드)",
        "tile_strain_ext": "변형률 (신율계)",
        "strain_source_label": "변형률 측정 소스: {src}",
        "src_crosshead": "크로스헤드 변위",
        "src_mv": "신율계 (mV)",
        "src_pulse": "신율계 (펄스)",
        "ext_lost_warning": "신율계 신호가 수신되지 않아 크로스헤드 변위로 계산했습니다.",
        
        # Graph
        "graph_title": "실시간 시험 곡선 그래프",
        "graph_ss": "응력 - 변형률 곡선",
        "graph_ld": "하중 - 변위 곡선",
        "axis_strain": "변형률 (%)",
        "axis_stress": "응력 (MPa)",
        "axis_disp": "변위 (mm)",
        "axis_load": "하중 (N)",
        
        # Results Table
        "results_title": "시험 결과 분석표",
        "col_pmax": "최대 하중 (N)",
        "col_rm": "강도 (MPa)",
        "col_rp02": "항복 강도 (MPa)",
        "col_e": "탄성 계수 (GPa)",
        "col_a": "연신율 (%)",
        "col_dl": "파단 변위 (mm)",
        "col_u": "흡수 에너지 (J)",
        "col_status": "시험 상태",
        "status_fractured": "파단 완료",
        "status_completed": "시험 완료",
        
        # Hardware Tab
        "hw_conn_title": "통신 포트 및 장비 설정",
        "hw_mode": "동작 모드:",
        "hw_mode_sim": "가상 시뮬레이터 (장비 없이 테스트)",
        "hw_mode_real": "실제 시험기 연결 (봉신 P2020 / P2014)",
        "hw_port": "통신 포트:",
        "btn_refresh": "포트 새로고침",
        "hw_baud": "통신 속도:",
        "hw_format": "통신 규격:",
        "btn_connect": "장비 연결",
        "btn_disconnect": "장비 연결 해제",
        "hw_status_disconnected": "● 장비 미연결 (가상 시뮬레이터 동작 중)",
        "hw_status_connected": "● 정상 연결됨",
        
        # Tare & Calibration
        "tare_title": "영점 맞춤",
        "btn_tare_load": "하중 영점 맞춤 (0.00 N)",
        "btn_tare_disp": "변위 영점 맞춤 (0.000 mm)",
        
        "calib_title": "장비 정밀 교정",
        "calib_load_title": "1) 로드셀 2점 하중 교정",
        "btn_calib_zero": "현재 센서값을 무부하 영점으로 설정",
        "calib_ref_label": "기준 하중값:",
        "btn_calib_span": "스팬 교정 실행",
        "calib_load_factor": "현재 하중 보정 계수:",
        
        "calib_speed_title": "2) 이동 속도 교정",
        "calib_target_speed": "목표 속도 (mm/min):",
        "calib_measured_dist": "1분간 실측 이동거리 (mm):",
        "btn_calib_speed": "속도 보정값 계산 및 적용",
        "calib_speed_factor": "현재 속도 보정 계수:",
        
        "packet_title": "실시간 데이터 수신 모니터",
        "btn_clear_log": "화면 지우기",

        # Preferences Tab (환경 설정)
        "pref_ext_group": "신율계(변위계) 설정",
        "pref_ext_use": "신율계 사용:",
        "pref_ext_off": "사용 안 함 (크로스헤드 변위 사용)",
        "pref_ext_on": "사용함 (신율계 적용)",
        "pref_ext_type": "신호 방식:",
        "pref_ext_mv": "mV 타입 (아날로그 mV/V)",
        "pref_ext_pulse": "펄스 타입 (엔코더 Pulse)",
        "pref_sec_mv": "mV 타입 설정",
        "pref_sec_pulse": "펄스 타입 설정",
        "pref_rated": "정격 출력 (mV/V):",
        "pref_fs": "정격 변위 (mm):",
        "pref_exc": "여자 전압 (V):",
        "pref_cal": "교정 계수:",
        "pref_zero_mv": "영점 오프셋 (mV):",
        "pref_res": "분해능 (mm/pulse):",
        "pref_invert": "방향 반전 (하강 시 감소)",
        "pref_gl": "표점거리 GL (mm):",
        "pref_span_hint": "정격 신호량: {mv:.3f} mV = {mm:.2f} mm",
        "pref_save": "설정 저장 및 적용",
        "pref_default": "기본값 복원",
        "pref_tare_ext": "신율계 영점 맞춤",
        "pref_status_group": "현재 적용 상태",
        "pref_live_group": "신율계 실시간 값",
        "pref_live_raw": "원시 신호",
        "pref_live_disp": "환산 변위",
        "pref_live_strain": "변형률",
        "pref_note": "신율계를 사용하면 탄성계수·항복강도·연신율을 신율계 변위로 계산하고, 시험 결과와 성적서에 측정 소스를 표기합니다.",
        "pref_note_off": "신율계를 사용하지 않으면 변형률은 크로스헤드 변위 기준으로 계산합니다.",
        "pref_saved": "환경 설정이 저장되었습니다. 다음 시험부터 적용됩니다.",
        "pref_reset_done": "기본값으로 복원했습니다.",
        "pref_state_on": "신율계 사용 · {type} · 표점거리 {gl:.1f} mm",
        "pref_state_off": "신율계 사용 안 함 · 변형률은 크로스헤드 변위 기준",
        "pref_tare_done": "신율계 영점을 맞췄습니다.",
        "pref_unapplied": "저장되지 않은 변경 사항이 있습니다.",
        
        # 다단계 시퀀스 (Sequence)
        "mode_sequence": "다단계 시퀀스 시험",
        "seq_group": "다단계 시험 시퀀스",
        "seq_summary_empty": "정의된 단계가 없습니다.",
        "seq_edit": "시퀀스 편집",
        "seq_preset": "표준 4단계",
        "seq_load": "불러오기",
        "seq_count": "총 {n}단계 · {name}",
        "seq_step_line": "{no}. {action}  {detail}",
        "seq_action_RAMP_LOAD": "목표 하중 가압",
        "seq_action_RAMP_DISP": "목표 변위 이동",
        "seq_action_HOLD": "유지",
        "seq_action_RAMP_TO_BREAK": "파단까지 가압",
        "seq_action_RETURN": "원점 복귀",
        "seq_desc_load": "{target:,.0f} N · {speed:.1f} mm/min",
        "seq_desc_disp": "{target:.2f} mm · {speed:.1f} mm/min",
        "seq_desc_hold": "{hold:.0f}초 유지",
        "seq_desc_break": "파단까지 · {speed:.1f} mm/min",
        "seq_desc_return": "원점까지 · {speed:.1f} mm/min",
        "seq_dialog_title": "다단계 시험 시퀀스 편집",
        "seq_col_no": "단계",
        "seq_col_action": "동작",
        "seq_col_target": "목표값",
        "seq_col_speed": "속도 (mm/min)",
        "seq_col_hold": "유지 시간 (s)",
        "seq_add": "단계 추가",
        "seq_remove": "단계 삭제",
        "seq_up": "위로",
        "seq_down": "아래로",
        "seq_ok": "적용",
        "seq_cancel": "취소",
        "seq_name_label": "프로그램 이름:",
        "seq_hint": "각 단계의 목표에 도달하면 다음 단계로 자동 전환합니다. 판정 주기는 통신 패킷 주기(약 10~20 Hz)이며 1~5 kHz 폐루프 제어는 하지 않습니다.",
        "seq_invalid_target": "목표값은 0보다 커야 합니다.",
        "seq_invalid_hold": "유지 시간은 0보다 커야 합니다.",
        "seq_total": "총 {n}단계",
        "seq_progress": "{total}단계 중 {no}단계 · {action}",
        "seq_finished": "시퀀스 종료",
        "seq_empty_error": "시퀀스 단계가 없습니다. 단계를 추가한 뒤 시험을 시작하세요.",
        "seq_preset_standard": "표준 인장 4단계",
        "seq_preset_disp": "변위 제어 3단계",
        "seq_status": "시퀀스 {no}/{total}단계: {action}",

        # 시편 세션 / 오버레이
        "session_group": "시편 세션 / 오버레이",
        "session_col_show": "보기",
        "session_col_session": "세션",
        "session_col_specimen": "시편 ID",
        "session_col_pmax": "최대 하중 (N)",
        "session_show_all": "전체 보기",
        "session_hide_all": "전체 숨김",
        "session_remove": "선택 삭제",
        "session_clear": "세션 비우기",
        "session_empty": "완료된 시편이 없습니다.",
        "session_count": "시편 {n}개",

        # 배치 통계
        "batch_group": "배치 통계 (선택 시편)",
        "batch_n": "선택 시편 {n}개",
        "batch_col_metric": "물성",
        "batch_col_mean": "평균",
        "batch_col_std": "표준편차",
        "batch_col_cv": "CV (%)",
        "batch_col_min": "최소",
        "batch_col_max": "최대",
        "batch_m_peak_load_n": "최대 하중 (N)",
        "batch_m_peak_stress_mpa": "강도 (MPa)",
        "batch_m_yield_stress_mpa": "항복강도 (MPa)",
        "batch_m_elastic_modulus_gpa": "탄성계수 (GPa)",
        "batch_m_elongation_pct": "연신율 (%)",
        "btn_batch_excel": "배치 요약 엑셀 (.xlsx)",
        "btn_batch_pdf": "배치 요약 PDF (.pdf)",
        "batch_export_empty": "내보낼 시편이 없습니다. 시험을 완료하거나 이력을 불러오세요.",
        "batch_export_done": "저장했습니다:\n{path}",

        # 시험 이력 / 무결성
        "history_btn": "시험 이력 ({n})",
        "history_title": "시험 이력 (자동 저장 · 무결성)",
        "history_col_time": "완료 시각",
        "history_col_specimen": "시편",
        "history_col_mode": "시험 모드",
        "history_col_pmax": "최대 하중 (N)",
        "history_col_rm": "강도 (MPa)",
        "history_col_integrity": "무결성",
        "history_refresh": "새로고침",
        "history_verify": "무결성 검증",
        "history_verify_chain": "전체 체인 검증",
        "history_load": "오버레이에 추가",
        "history_close": "닫기",
        "history_empty": "저장된 시험이 없습니다.",
        "history_count": "총 {n}건 · 정상 {ok}건",
        "history_integrity_ok": "정상",
        "history_integrity_bad": "불일치",
        "history_integrity_unchecked": "미검증",
        "history_chain_ok": "전체 {n}건 연결 정상",
        "history_chain_bad": "문제 {n}건",
        "history_loaded": "{id} 시험을 오버레이에 추가했습니다.",
        "history_duplicate": "이미 오버레이에 있는 시험입니다.",
        "history_load_failed": "이력을 불러오지 못했습니다.",
        "history_dir": "저장 위치: {path}",
        "hist_saved": "시험 이력 저장 완료 · 무결성 {status}",
        "hist_save_failed": "시험 이력을 저장하지 못했습니다.",
        "hist_step_col": "단계",
        "hist_step_action": "동작",
        "hist_step_time": "시작 (s)",
        "hist_step_end": "종료 (s)",
        "hist_step_load": "종료 하중 (N)",
        "hist_step_outcome": "결과",

        # Status Bar

        # 제어 방식 및 소프트 PID
        "ctl_group": "제어 방식 및 PID",
        "ctl_mode": "제어 방식:",
        "ctl_mode_disp": "변위 속도 (mm/min)",
        "ctl_mode_load": "하중 속도 (N/min)",
        "ctl_mode_stress": "응력 속도 (MPa/s)",
        "ctl_mode_hold": "하중 유지 (N)",
        "ctl_rate_load": "목표 하중 속도:",
        "ctl_rate_stress": "목표 응력 속도:",
        "ctl_rate_hold": "접근 하중 속도:",
        "ctl_rate_disp": "시험 속도:",
        "ctl_pid_mode": "PID 모드:",
        "ctl_gains": "게인:",
        "ctl_save_gains": "게인 저장",
        "ctl_gains_saved": "{name} 게인을 저장했습니다.",
        "ctl_hint": "게인은 추정 강성으로 환산한 변위 오차 기준입니다. 통신 주기(20~50 Hz)보다 빠른 응답은 제어하지 않습니다.",
        "ctl_delay": "지연 (ms):",
        "ctl_rate": "주기 (Hz):",
        "ctl_status": "제어 상태:",
        "ctl_status_idle": "대기 중",
        "ctl_live_speed": "시험 중 실시간 속도 변경 지원 (SPD 명령)",
        "ctl_live_help": "인디케이터가 시험 중 SPD 명령을 받는 것이 확인된 경우에만 켭니다. 끄면 초기 강성으로 환산한 속도를 한 번만 넣습니다.",
        "ctl_hold_needs_mode": "하중 유지는 유지 시험 모드에서만 동작합니다.",
        "pid_src_measure": "실측",
        "pid_src_prior": "재질 추정",
        "pid_src_none": "없음",
        "ctl_result": "추종 오차 {follow:.1f}% · 오버슈트 {over:.1f}% · 유지 오차 {hold:.1f}%",

        # Status Bar
        "status_ready": "장비 상태: 대기 중 | 가상 시뮬레이터 모드",
        "status_running": "시험 진행 중... [모드: {mode}, 시편: {specimen}]",
        "status_done": "시험 완료: {reason} | 총 계측점: {count}개",
        "status_seq": "시퀀스 진행... [{no}/{total}단계 {action} · {specimen}]",

        # 빠른 시험 어시스턴트 (자연어 명령 → 시편 세팅 카드 → 시험·자동 출력)
        "asst_group": "빠른 시험 어시스턴트",
        "asst_placeholder": "예: 인장시험으로 시험해줘 / SUS304 판재 12.5x3.2 표점 50 인장 5mm/min",
        "asst_open": "세팅 카드 열기",
        "asst_example_1": "인장시험으로 시험해줘",
        "asst_example_2": "SUS304 판재 12.5x3.2 표점 50 인장 5mm/min",
        "asst_example_3": "NBR 봉재 직경 10 압축 50mm/min",
        "asst_example_1_label": "인장 기본",
        "asst_example_2_label": "SUS304 판재",
        "asst_example_3_label": "NBR 압축",
        "asst_card_title": "시편 세팅 확인",
        "asst_badge_plan": "명령 인식 완료",
        "asst_badge_run": "시험 진행 중",
        "asst_badge_done": "시험 완료",
        "asst_badge_fail": "자동 저장 실패",
        "asst_sum_mode": "시험 종류",
        "asst_sum_standard": "적용 규격",
        "asst_sum_material": "재질",
        "asst_sum_control": "제어 방식",
        "asst_sum_speed": "속도",
        "asst_sum_pid": "PID 모드",
        "asst_sum_specimen": "시편 번호",
        "asst_shape": "시편 형상",
        "asst_shape_flat": "판재",
        "asst_shape_round": "봉재",
        "asst_width": "폭 (mm)",
        "asst_thickness": "두께 (mm)",
        "asst_diameter": "직경 (mm)",
        "asst_gauge_length": "표점거리 (mm)",
        "asst_span_length": "지간거리 (mm)",
        "asst_enter": "입력",
        "asst_missing_hint": "입력 필요: {fields}",
        "asst_enter_hint": "치수를 입력한 뒤 시험을 시작할 수 있습니다.",
        "asst_auto_save": "시험 완료 후 로우데이터(Excel) + 성적서(PDF) 자동 저장",
        "asst_save_dir": "저장 위치: {path}",
        "asst_start": "시편 세팅 완료 · 시험 시작",
        "asst_cancel": "취소",
        "asst_close": "닫기",
        "asst_running": "시험 진행 중 · {mode} · 시편 {specimen}",
        "asst_running_hint": "완료되면 로우데이터(Excel)와 성적서(PDF)를 자동으로 저장합니다.",
        "asst_done_title": "로우데이터(Excel) · 성적서(PDF) 자동 저장 완료",
        "asst_done_summary": "최대 하중 {load} N · 강도 {stress} MPa · 시편 {specimen}",
        "asst_file_excel": "로우데이터 (Excel)",
        "asst_file_pdf": "성적서 (PDF)",
        "asst_export_failed": "자동 저장에 실패했습니다: {error}",
        "asst_export_skipped": "시험 완료 · 자동 저장 꺼짐",
        "asst_note_mat_default": "재질을 말하지 않아 기본 SS400으로 설정했습니다.",
        "asst_note_mode_default": "시험 종류를 찾지 못해 인장 시험으로 설정했습니다.",
        "asst_note_speed_default": "속도를 말하지 않아 권장 속도 {value} mm/min을 적용했습니다.",
        "asst_note_rate_default": "목표 속도를 말하지 않아 기본값 {value} {unit}을 적용했습니다.",
        "asst_note_shape_tube": "관형 시편은 현재 판재·봉재 입력만 지원합니다. 판재로 입력해 주세요.",
        "asst_note_sequence": "시퀀스는 화면에 편집된 프로그램을 그대로 사용합니다.",
        "asst_note_pid_material": "재질에 맞춰 {pid} 프리셋을 선택했습니다.",
        "asst_pid_metal": "PID 3: 고강성 (금속)",
        "asst_pid_film": "PID 2: 중질 (필름·복합재)",
        "asst_pid_elastomer": "PID 1: 연질 (플라스틱·고무·스프링)",
        "asst_strength": "강도",
        "asst_busy": "시험 진행 중에는 새 명령을 시작할 수 없습니다.",
        "asst_change_dir": "폴더 변경",

        # 저장 폴더 · 시험 후 저장 선택
        "save_rule_flat": "지정 폴더에 바로 저장",
        "save_rule_date": "날짜별 폴더 (YYYY-MM-DD)",
        "save_rule_mode": "시험종류별 폴더 (인장·압축·굽힘)",
        "save_rule_specimen": "시편명별 폴더 (시편 번호)",
        "save_rule_date_mode": "날짜 / 시험종류별 폴더",
        "pref_save_group": "데이터 · 성적서 저장 폴더 설정",
        "pref_save_dir": "기본 저장 폴더:",
        "pref_save_browse": "폴더 선택...",
        "pref_save_rule": "폴더 분류 방식:",
        "pref_save_ask_after": "시험 완료 후 저장할 폴더 선택 창 띄우기",
        "pref_save_preview": "저장 예시: {path}",
        "post_title": "시험 완료 — 결과 저장",
        "post_summary_group": "시험 완료 요약",
        "post_save_group": "저장 위치 및 형식 선택",
        "post_target_dir": "기준 폴더:",
        "post_browse": "폴더 선택...",
        "post_rule": "폴더 분류:",
        "post_final_path": "실제 저장 폴더:",
        "post_save_excel": "로우데이터 (Excel .xlsx)",
        "post_save_pdf": "성적서 (PDF .pdf)",
        "post_btn_save": "선택한 폴더에 저장",
        "post_btn_skip": "저장 안 함 (닫기)",
        "post_need_one": "Excel 또는 PDF 중 하나 이상을 선택해 주세요.",
        "post_saved_ok": "저장을 완료했습니다.",
        "post_save_fail": "저장에 실패했습니다: {error}",
    },
    
    "EN": {
        # App Title & Tabs
        "app_title": "SALT SW VER.1 — Universal Testing Machine Control System",
        "tab_dashboard": "Test Control and Real-time Monitoring",
        "tab_hardware": "Hardware and Precision Calibration",
        "tab_preferences": "Preferences",
        "brand_sub": "Universal Testing Machine Control System",
        
        # Test Modes
        "mode_title": "Select Test Mode",
        "mode_tensile": "Tensile Test",
        "mode_compression": "Compression Test",
        "mode_bending": "Flexural / Bending Test",
        "mode_holding": "Holding Test",
        
        # Specimen
        "spec_title": "Specimen Parameters",
        "spec_id": "Specimen ID:",
        "spec_mat": "Material:",
        "spec_type": "Specimen Geometry:",
        "spec_type_flat": "Flat (Rectangular)",
        "spec_type_round": "Round (Cylindrical)",
        "spec_width": "Width (mm):",
        "spec_dia": "Diameter (mm):",
        "spec_thick": "Thickness (mm):",
        "spec_l0": "Gauge Length (mm):",
        "spec_auto_id": "Auto-increment specimen ID after test",
        
        # Conditions
        "cond_title": "Control Parameters",
        "cond_speed": "Test Speed (mm/min):",
        "cond_drop": "Fracture Threshold (%):",
        "cond_bend_type": "Bending Method:",
        "cond_bend_3p": "3-Point Bending",
        "cond_bend_4p": "4-Point Bending",
        "cond_span": "Support Span (L, mm):",
        "cond_hold_type": "Holding Control Mode:",
        "cond_hold_load": "Load Hold (Creep)",
        "cond_hold_disp": "Displacement Hold (Relaxation)",
        "cond_hold_val": "Target Value (N or mm):",
        "cond_hold_dur": "Hold Duration (sec):",
        
        # Machine Control Buttons
        "ctrl_title": "Machine Operation",
        "btn_start": "START TEST",
        "btn_stop": "EMERGENCY STOP",
        "btn_origin": "Zero Return",
        "btn_reset": "Reset Data",
        
        # Exports
        "export_title": "Data Export",
        "btn_excel": "Export Excel (.xlsx)",
        "btn_pdf": "Export Certificate (.pdf)",
        
        # Readout Tiles
        "tile_load": "LOAD",
        "tile_disp": "DISPLACEMENT",
        "tile_stress": "STRESS",
        "tile_strain": "STRAIN",
        "tile_ext": "EXTENSOMETER",
        "tile_strain_ch": "STRAIN (CROSSHEAD)",
        "tile_strain_ext": "STRAIN (EXTENSOMETER)",
        "strain_source_label": "Strain source: {src}",
        "src_crosshead": "Crosshead displacement",
        "src_mv": "Extensometer (mV)",
        "src_pulse": "Extensometer (pulse)",
        "ext_lost_warning": "No extensometer signal received; strain was calculated from crosshead displacement.",
        
        # Graph
        "graph_title": "Real-time Test Curve",
        "graph_ss": "Stress - Strain Curve",
        "graph_ld": "Load - Displacement Curve",
        "axis_strain": "Strain (%)",
        "axis_stress": "Stress (MPa)",
        "axis_disp": "Displacement (mm)",
        "axis_load": "Load (N)",
        
        # Results Table
        "results_title": "Mechanical Properties Results",
        "col_pmax": "Peak Load (N)",
        "col_rm": "Strength (MPa)",
        "col_rp02": "Rp0.2 (MPa)",
        "col_e": "E (GPa)",
        "col_a": "Elongation (%)",
        "col_dl": "Break Disp (mm)",
        "col_u": "Energy (J)",
        "col_status": "Status",
        "status_fractured": "Fractured",
        "status_completed": "Completed",
        
        # Hardware Tab
        "hw_conn_title": "Serial Interface & Hardware Setup",
        "hw_mode": "Operation Mode:",
        "hw_mode_sim": "Virtual Physical Simulator",
        "hw_mode_real": "Hardware (Bongshin P2020 / P2014)",
        "hw_port": "Serial COM Port:",
        "btn_refresh": "Refresh Ports",
        "hw_baud": "Baudrate:",
        "hw_format": "Data Format:",
        "btn_connect": "Connect",
        "btn_disconnect": "Disconnect",
        "hw_status_disconnected": "● Disconnected (Virtual Simulator Active)",
        "hw_status_connected": "● Connected",
        
        # Tare & Calibration
        "tare_title": "Zero / Tare Calibration",
        "btn_tare_load": "Tare Load (0.00 N)",
        "btn_tare_disp": "Tare Disp (0.000 mm)",
        
        "calib_title": "Precision Calibration",
        "calib_load_title": "1) Load Cell 2-Point Calibration",
        "btn_calib_zero": "Set Current Load as Zero Offset",
        "calib_ref_label": "Reference Load:",
        "btn_calib_span": "Execute Span Calibration",
        "calib_load_factor": "Current Load Scale Factor:",
        
        "calib_speed_title": "2) Crosshead Speed Calibration",
        "calib_target_speed": "Target Speed (mm/min):",
        "calib_measured_dist": "Measured Distance in 60s (mm):",
        "btn_calib_speed": "Calculate & Apply Speed Factor",
        "calib_speed_factor": "Current Speed Scale Factor:",
        
        "packet_title": "Raw RS-232 Packet Monitor",
        "btn_clear_log": "Clear Log",

        # Preferences Tab
        "pref_ext_group": "Extensometer Setup",
        "pref_ext_use": "Extensometer:",
        "pref_ext_off": "Not used (crosshead displacement)",
        "pref_ext_on": "Enabled (extensometer applied)",
        "pref_ext_type": "Signal type:",
        "pref_ext_mv": "mV type (analog mV/V)",
        "pref_ext_pulse": "Pulse type (encoder)",
        "pref_sec_mv": "mV Type Parameters",
        "pref_sec_pulse": "Pulse Type Parameters",
        "pref_rated": "Rated output (mV/V):",
        "pref_fs": "Full-scale travel (mm):",
        "pref_exc": "Excitation (V):",
        "pref_cal": "Calibration factor:",
        "pref_zero_mv": "Zero offset (mV):",
        "pref_res": "Resolution (mm/pulse):",
        "pref_invert": "Invert direction (decreases on downstroke)",
        "pref_gl": "Gauge length GL (mm):",
        "pref_span_hint": "Rated signal: {mv:.3f} mV = {mm:.2f} mm",
        "pref_save": "Save and Apply",
        "pref_default": "Restore Defaults",
        "pref_tare_ext": "Tare Extensometer",
        "pref_status_group": "Active Configuration",
        "pref_live_group": "Extensometer Live Value",
        "pref_live_raw": "Raw signal",
        "pref_live_disp": "Converted travel",
        "pref_live_strain": "Strain",
        "pref_note": "With an extensometer, modulus, yield strength and elongation are calculated from extensometer travel, and the strain source is recorded in results and reports.",
        "pref_note_off": "Without an extensometer, strain is calculated from crosshead displacement.",
        "pref_saved": "Preferences saved. Applied from the next test.",
        "pref_reset_done": "Defaults restored.",
        "pref_state_on": "Extensometer active · {type} · gauge length {gl:.1f} mm",
        "pref_state_off": "Extensometer off · strain from crosshead displacement",
        "pref_tare_done": "Extensometer zero set.",
        "pref_unapplied": "There are unsaved changes.",
        
        # Multi-step Sequence
        "mode_sequence": "Multi-step Sequence",
        "seq_group": "Multi-step Test Sequence",
        "seq_summary_empty": "No steps defined.",
        "seq_edit": "Edit Sequence",
        "seq_preset": "Standard 4 steps",
        "seq_load": "Load",
        "seq_count": "{n} steps · {name}",
        "seq_step_line": "{no}. {action}  {detail}",
        "seq_action_RAMP_LOAD": "Ramp to load",
        "seq_action_RAMP_DISP": "Ramp to displacement",
        "seq_action_HOLD": "Hold",
        "seq_action_RAMP_TO_BREAK": "Ramp to break",
        "seq_action_RETURN": "Return to origin",
        "seq_desc_load": "{target:,.0f} N · {speed:.1f} mm/min",
        "seq_desc_disp": "{target:.2f} mm · {speed:.1f} mm/min",
        "seq_desc_hold": "hold {hold:.0f} s",
        "seq_desc_break": "to break · {speed:.1f} mm/min",
        "seq_desc_return": "to origin · {speed:.1f} mm/min",
        "seq_dialog_title": "Multi-step Test Sequence Editor",
        "seq_col_no": "Step",
        "seq_col_action": "Action",
        "seq_col_target": "Target",
        "seq_col_speed": "Speed (mm/min)",
        "seq_col_hold": "Hold (s)",
        "seq_add": "Add Step",
        "seq_remove": "Remove Step",
        "seq_up": "Move Up",
        "seq_down": "Move Down",
        "seq_ok": "Apply",
        "seq_cancel": "Cancel",
        "seq_name_label": "Program name:",
        "seq_hint": "Each step advances automatically when its target is reached. Decision rate follows the serial packet rate (about 10-20 Hz); no 1-5 kHz closed-loop control is performed.",
        "seq_invalid_target": "Target must be greater than 0.",
        "seq_invalid_hold": "Hold time must be greater than 0.",
        "seq_total": "{n} steps",
        "seq_progress": "Step {no} of {total} · {action}",
        "seq_finished": "Sequence finished",
        "seq_empty_error": "The sequence has no steps. Add steps before starting a test.",
        "seq_preset_standard": "Standard tensile (4 steps)",
        "seq_preset_disp": "Displacement control (3 steps)",
        "seq_status": "Sequence step {no}/{total}: {action}",

        # Specimen session / overlay
        "session_group": "Specimen Session / Overlay",
        "session_col_show": "Show",
        "session_col_session": "Session",
        "session_col_specimen": "Specimen ID",
        "session_col_pmax": "Peak Load (N)",
        "session_show_all": "Show All",
        "session_hide_all": "Hide All",
        "session_remove": "Remove",
        "session_clear": "Clear Session",
        "session_empty": "No completed specimens.",
        "session_count": "{n} specimens",

        # Batch statistics
        "batch_group": "Batch Statistics (selected)",
        "batch_n": "{n} specimens selected",
        "batch_col_metric": "Property",
        "batch_col_mean": "Mean",
        "batch_col_std": "Std Dev",
        "batch_col_cv": "CV (%)",
        "batch_col_min": "Min",
        "batch_col_max": "Max",
        "batch_m_peak_load_n": "Peak Load (N)",
        "batch_m_peak_stress_mpa": "Strength (MPa)",
        "batch_m_yield_stress_mpa": "Rp0.2 (MPa)",
        "batch_m_elastic_modulus_gpa": "E (GPa)",
        "batch_m_elongation_pct": "A (%)",
        "btn_batch_excel": "Batch Summary Excel (.xlsx)",
        "btn_batch_pdf": "Batch Summary PDF (.pdf)",
        "batch_export_empty": "No specimens to export. Complete a test or load a history record.",
        "batch_export_done": "Saved:\n{path}",

        # Test history / integrity
        "history_btn": "Test History ({n})",
        "history_title": "Test History (auto-saved · integrity)",
        "history_col_time": "Completed",
        "history_col_specimen": "Specimen",
        "history_col_mode": "Test Mode",
        "history_col_pmax": "Peak Load (N)",
        "history_col_rm": "Strength (MPa)",
        "history_col_integrity": "Integrity",
        "history_refresh": "Refresh",
        "history_verify": "Verify Integrity",
        "history_verify_chain": "Verify Full Chain",
        "history_load": "Add to Overlay",
        "history_close": "Close",
        "history_empty": "No saved tests.",
        "history_count": "{n} records · {ok} valid",
        "history_integrity_ok": "Valid",
        "history_integrity_bad": "Mismatch",
        "history_integrity_unchecked": "Not checked",
        "history_chain_ok": "All {n} records linked, valid",
        "history_chain_bad": "{n} problem(s)",
        "history_loaded": "Added {id} to the overlay.",
        "history_duplicate": "This test is already on the overlay.",
        "history_load_failed": "Could not load the history record.",
        "history_dir": "Location: {path}",
        "hist_saved": "Test saved to history · integrity {status}",
        "hist_save_failed": "Could not save the test to history.",
        "hist_step_col": "Step",
        "hist_step_action": "Action",
        "hist_step_time": "Start (s)",
        "hist_step_end": "End (s)",
        "hist_step_load": "End Load (N)",
        "hist_step_outcome": "Outcome",

        # Status Bar

        # Control method and soft PID
        "ctl_group": "Control Method and PID",
        "ctl_mode": "Method:",
        "ctl_mode_disp": "Displacement rate (mm/min)",
        "ctl_mode_load": "Load rate (N/min)",
        "ctl_mode_stress": "Stress rate (MPa/s)",
        "ctl_mode_hold": "Load hold (N)",
        "ctl_rate_load": "Load rate:",
        "ctl_rate_stress": "Stress rate:",
        "ctl_rate_hold": "Approach rate:",
        "ctl_rate_disp": "Test speed:",
        "ctl_pid_mode": "PID mode:",
        "ctl_gains": "Gains:",
        "ctl_save_gains": "Save Gains",
        "ctl_gains_saved": "Saved {name} gains.",
        "ctl_hint": "Gains apply to displacement error scaled by the estimated stiffness. Response faster than the serial packet rate (20-50 Hz) is not controlled.",
        "ctl_delay": "Delay (ms):",
        "ctl_rate": "Rate (Hz):",
        "ctl_status": "Status:",
        "ctl_status_idle": "Idle",
        "ctl_live_speed": "Live speed change during test (SPD command)",
        "ctl_live_help": "Enable only when the indicator is confirmed to accept SPD commands during a test. When off, one fixed speed from the initial stiffness is used.",
        "ctl_hold_needs_mode": "Load hold works with the holding test mode.",
        "pid_src_measure": "measured",
        "pid_src_prior": "material estimate",
        "pid_src_none": "none",
        "ctl_result": "Tracking error {follow:.1f}% · overshoot {over:.1f}% · hold error {hold:.1f}%",

        # Status Bar
        "status_ready": "Machine Status: READY | Virtual Simulator Mode",
        "status_running": "Testing in progress... [Mode: {mode}, Specimen: {specimen}]",
        "status_done": "Test Completed: {reason} | Total Samples: {count}",
        "status_seq": "Sequence running... [step {no}/{total} {action} · {specimen}]",

        # Quick test assistant (natural-language command -> setup card -> test & auto report)
        "asst_group": "Quick Test Assistant",
        "asst_placeholder": "e.g. run a tensile test / SUS304 flat 12.5x3.2 gauge 50 tensile 5mm/min",
        "asst_open": "Open Setup Card",
        "asst_example_1": "run a tensile test",
        "asst_example_2": "SUS304 flat 12.5x3.2 gauge 50 tensile 5mm/min",
        "asst_example_3": "NBR round diameter 10 compression 50mm/min",
        "asst_example_1_label": "Tensile default",
        "asst_example_2_label": "SUS304 flat",
        "asst_example_3_label": "NBR compression",
        "asst_card_title": "Specimen Setup Check",
        "asst_badge_plan": "Command recognized",
        "asst_badge_run": "Test running",
        "asst_badge_done": "Test complete",
        "asst_badge_fail": "Auto report failed",
        "asst_sum_mode": "Test mode",
        "asst_sum_standard": "Standard",
        "asst_sum_material": "Material",
        "asst_sum_control": "Control",
        "asst_sum_speed": "Speed",
        "asst_sum_pid": "PID profile",
        "asst_sum_specimen": "Specimen ID",
        "asst_shape": "Geometry",
        "asst_shape_flat": "Flat",
        "asst_shape_round": "Round",
        "asst_width": "Width (mm)",
        "asst_thickness": "Thickness (mm)",
        "asst_diameter": "Diameter (mm)",
        "asst_gauge_length": "Gauge length (mm)",
        "asst_span_length": "Support span (mm)",
        "asst_enter": "Enter",
        "asst_missing_hint": "Required: {fields}",
        "asst_enter_hint": "Enter the dimensions to start the test.",
        "asst_auto_save": "Save raw data (Excel) and test report (PDF) when the test completes",
        "asst_save_dir": "Save folder: {path}",
        "asst_start": "Specimen set · Start test",
        "asst_cancel": "Cancel",
        "asst_close": "Close",
        "asst_running": "Test running · {mode} · specimen {specimen}",
        "asst_running_hint": "Raw data (Excel) and the test report (PDF) are saved automatically on completion.",
        "asst_done_title": "Raw data (Excel) and test report (PDF) saved automatically",
        "asst_done_summary": "Peak load {load} N · strength {stress} MPa · specimen {specimen}",
        "asst_file_excel": "Raw data (Excel)",
        "asst_file_pdf": "Test report (PDF)",
        "asst_export_failed": "Automatic save failed: {error}",
        "asst_export_skipped": "Test complete · automatic save was off",
        "asst_note_mat_default": "No material given, so SS400 was set.",
        "asst_note_mode_default": "No test mode found, so tensile was set.",
        "asst_note_speed_default": "No speed given, so the recommended {value} mm/min was applied.",
        "asst_note_rate_default": "No target rate given, so the default {value} {unit} was applied.",
        "asst_note_shape_tube": "Tube specimens are not supported in the setup card. Enter it as a flat specimen.",
        "asst_note_sequence": "The sequence program edited on screen is used as is.",
        "asst_note_pid_material": "Selected the {pid} preset for this material.",
        "asst_pid_metal": "PID 3: High stiffness (metal)",
        "asst_pid_film": "PID 2: Medium (film, composite)",
        "asst_pid_elastomer": "PID 1: Soft (plastic, rubber, spring)",
        "asst_strength": "strength",
        "asst_busy": "A test is running. Finish or stop it before starting a new one.",
        "asst_change_dir": "Change Folder",

        # Save folders & post-test save dialog
        "save_rule_flat": "Save directly in selected folder",
        "save_rule_date": "By date (YYYY-MM-DD)",
        "save_rule_mode": "By test mode (Tensile / Compression / Bending)",
        "save_rule_specimen": "By specimen ID",
        "save_rule_date_mode": "By date / test mode",
        "pref_save_group": "Data & Report Save Folder",
        "pref_save_dir": "Default folder:",
        "pref_save_browse": "Browse...",
        "pref_save_rule": "Folder grouping:",
        "pref_save_ask_after": "Ask where to save after each test completes",
        "pref_save_preview": "Example path: {path}",
        "post_title": "Test Complete — Save Results",
        "post_summary_group": "Test Summary",
        "post_save_group": "Save Location & Files",
        "post_target_dir": "Base folder:",
        "post_browse": "Browse...",
        "post_rule": "Folder grouping:",
        "post_final_path": "Target folder:",
        "post_save_excel": "Raw data (Excel .xlsx)",
        "post_save_pdf": "Test report (PDF .pdf)",
        "post_btn_save": "Save to Folder",
        "post_btn_skip": "Close Without Saving",
        "post_need_one": "Select at least one format (Excel or PDF).",
        "post_saved_ok": "Saved successfully.",
        "post_save_fail": "Save failed: {error}",
    }
}


# ---------------------------------------------------------------------------
# 시험 모드별 강도 명칭 (인장 = 인장강도, 압축 = 압축강도, 굽힘 = 굽힘강도,
# 유지·시퀀스 = 최대 응력)
# ---------------------------------------------------------------------------
STRENGTH_TERMS = {
    "TENSILE": {
        "name": {"KO": "인장강도", "EN": "Tensile Strength"},
        "symbol": "UTS",
        "note": {"KO": "최대 인장 응력", "EN": "Ultimate Tensile Stress"},
    },
    "COMPRESSION": {
        "name": {"KO": "압축강도", "EN": "Compressive Strength"},
        "symbol": "UCS",
        "note": {"KO": "최대 압축 응력", "EN": "Ultimate Compressive Stress"},
    },
    "BENDING": {
        "name": {"KO": "굽힘강도", "EN": "Flexural Strength"},
        "symbol": "UFS",
        "note": {"KO": "최대 굽힘 응력", "EN": "Ultimate Flexural Stress"},
    },
    "PEAK": {
        "name": {"KO": "최대 응력", "EN": "Peak Stress"},
        "symbol": "Peak",
        "note": {"KO": "시험 중 최대 응력", "EN": "Maximum Stress During Test"},
    },
}

# 시험 모드 이름/값에 섞여 있는 낱말 → 강도 명칭 키
STRENGTH_MODE_ALIASES = {
    "TENSILE": "TENSILE",
    "인장": "TENSILE",
    "COMPRESSION": "COMPRESSION",
    "압축": "COMPRESSION",
    "BENDING": "BENDING",
    "굽힘": "BENDING",
    "HOLDING": "PEAK",
    "HOLD": "PEAK",
    "KEEPING": "PEAK",
    "유지": "PEAK",
    "SEQUENCE": "PEAK",
    "시퀀스": "PEAK",
}


def strength_key(mode) -> str:
    """시험 모드(TestMode Enum 또는 문자열)를 강도 명칭 키로 바꾼다.

    인장 → TENSILE, 압축 → COMPRESSION, 굽힘 → BENDING,
    유지·시퀀스·그 밖의 모드 → PEAK
    """
    name = getattr(mode, "name", None)
    if isinstance(name, str) and name.upper() in STRENGTH_TERMS:
        return name.upper()

    text = str(getattr(mode, "value", mode) or "")
    upper = text.upper()
    if upper in STRENGTH_TERMS:
        return upper
    if upper in STRENGTH_MODE_ALIASES:
        return STRENGTH_MODE_ALIASES[upper]
    for alias, key in STRENGTH_MODE_ALIASES.items():
        if alias in text or alias in upper:
            return key
    return "PEAK"


def strength_name(mode, lang: str = "KO") -> str:
    """모드별 강도 이름 (인장강도 / 압축강도 / 굽힘강도 / 최대 응력)"""
    term = STRENGTH_TERMS[strength_key(mode)]
    return term["name"].get(lang, term["name"]["KO"])


def strength_symbol(mode) -> str:
    """모드별 강도 기호 (UTS / UCS / UFS / Peak)"""
    return STRENGTH_TERMS[strength_key(mode)]["symbol"]


def strength_note(mode, lang: str = "KO") -> str:
    """모드별 강도 비고 문구"""
    term = STRENGTH_TERMS[strength_key(mode)]
    return term["note"].get(lang, term["note"]["KO"])


def strength_property_label(mode, lang: str = "KO", unit: str = "MPa",
                            with_symbol: bool = True) -> str:
    """표 머리글용 강도 명칭 (예: '압축강도 (UCS, MPa)')"""
    name = strength_name(mode, lang)
    key = strength_key(mode)
    # 유지·시퀀스는 고유 기호가 없으므로 기호 없이 표기한다
    if not with_symbol or key == "PEAK":
        return f"{name} ({unit})" if unit else name
    symbol = strength_symbol(mode)
    return f"{name} ({symbol}, {unit})" if unit else f"{name} ({symbol})"


def batch_strength_label(modes, lang: str = "KO", unit: str = "MPa",
                         style: str = "full") -> str:
    """배치 표의 강도(peak_stress) 열 이름

    - 모드가 하나면 그 모드 명칭을 쓰고, 섞여 있으면 일반 명칭을 쓴다.
    - style: "full"  → '압축강도 (UCS, MPa)' / 'Compressive Strength (UCS, MPa)'
             "short" → '압축강도 (MPa)'      / 'Compressive Strength (MPa)'
             "symbol"→ 'UCS (MPa)'           / 'UCS (MPa)'
    """
    keys = {strength_key(m) for m in modes}
    if len(keys) == 1:
        key = keys.pop()
        if style == "symbol":
            if key == "PEAK":
                return f"{strength_name(key, lang)} ({unit})"
            return f"{strength_symbol(key)} ({unit})"
        return strength_property_label(key, lang, unit, with_symbol=(style == "full"))
    neutral = tr(lang, "batch_m_peak_stress_mpa", f"Strength ({unit})")
    return neutral


def tr(lang: str, key: str, default: str = "") -> str:
    """언어 팩에서 문자열 조회 (없으면 한국어 → 키 순서로 대체)"""
    pack = TRANSLATIONS.get(lang) or TRANSLATIONS["KO"]
    if key in pack:
        return pack[key]
    fallback = TRANSLATIONS["KO"].get(key)
    return fallback if fallback is not None else (default or key)


def step_action_label(action_value: str, lang: str = "KO") -> str:
    """시퀀스 동작 이름 조회 (RAMP_LOAD 등)"""
    return tr(lang, f"seq_action_{action_value}", action_value)


def metric_label(metric_key: str, lang: str = "KO") -> str:
    """배치 통계 물성 이름 조회 (peak_load_n 등)"""
    return tr(lang, f"batch_m_{metric_key}", metric_key)
