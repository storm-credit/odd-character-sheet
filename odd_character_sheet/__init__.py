"""
odd-character-sheet — Character reference sheet spec generator.

Higgsfield Soul Cinema 업로드용 캐릭터 레퍼런스 시트 20~54장을 체계적으로
생성할 수 있도록 *변수 세트*와 *sheet.yaml 매니페스트*를 만들어준다.

실제 이미지 생성은 각 프로젝트의 엔진(Imagen/Gemini 등)이 담당.
이 모듈은 "어떤 각도 × 어떤 표정 × 어떤 의상" 을 정의하고 프롬프트 variables
리스트를 뽑아준다.

Usage:
    from odd_character_sheet import build_sheet_spec

    spec = build_sheet_spec(
        character_id="KR-02/female",
        base_anchor="late-teen girl, large round eyes, soft jawline",
        outfit="oversized dark navy hoodie, black leggings, white socks",
        preset="soul_cinema_20",   # 또는 soul_cinema_54
    )
    # spec.entries: [{"filename": "char_front.png", "variables": {...}}, ...]
    # spec.manifest: sheet.yaml 구조
"""
from .spec import build_sheet_spec, CharacterSheetSpec, SheetEntry
from .presets import list_presets, get_preset

__all__ = [
    "build_sheet_spec",
    "CharacterSheetSpec",
    "SheetEntry",
    "list_presets",
    "get_preset",
]

__version__ = "0.1.0"
