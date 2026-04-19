"""Sheet presets — 각도 × 표정 × 포즈 조합 설정."""
from __future__ import annotations


# Soul Cinema 규칙 (Higgsfield 공식):
# - 20+ 얼굴 선명 사진 권장
# - 한 사람만, 다양한 각도

PRESETS = {
    "soul_cinema_20": {
        "description": "Soul Cinema 최소 세트 (20장)",
        "angles": ["front", "three_quarter_left", "three_quarter_right", "side_left", "side_right"],
        "expressions": ["neutral", "soft_smile", "quiet_sad", "worried"],
        "compositions": ["closeup"],
    },
    "soul_cinema_54": {
        "description": "Soul Cinema 확장 세트 (54장) — 저승DM 어덜트 버전 기준",
        "angles": ["front", "three_quarter_left", "three_quarter_right", "side_left", "side_right", "slight_up", "slight_down"],
        "expressions": ["neutral", "soft_smile", "quiet_sad", "worried", "distant", "gentle_surprise", "eyes_closed"],
        "compositions": ["closeup", "medium_shot", "full_body"],
    },
    "custom": {
        "description": "사용자 정의",
        "angles": [],
        "expressions": [],
        "compositions": [],
    },
}


def list_presets() -> list[str]:
    return sorted(PRESETS.keys())


def get_preset(name: str) -> dict:
    if name not in PRESETS:
        raise KeyError(f"unknown preset: {name}. available: {list_presets()}")
    return PRESETS[name]
