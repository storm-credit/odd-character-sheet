"""Sheet spec builder — 조합 → 파일 목록 + 프롬프트 변수 생성."""
from __future__ import annotations
from dataclasses import dataclass, field, asdict
from typing import Optional

from .presets import get_preset


@dataclass
class SheetEntry:
    """시트 1장의 스펙."""
    filename: str           # 예: "char_front_neutral_closeup.png"
    angle: str
    expression: str
    composition: str
    variables: dict = field(default_factory=dict)  # 프롬프트 렌더링용

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass
class CharacterSheetSpec:
    character_id: str
    base_anchor: str
    outfit: str
    preset_name: str
    entries: list[SheetEntry]

    @property
    def manifest(self) -> dict:
        """sheet.yaml 매니페스트 구조."""
        return {
            "character_id": self.character_id,
            "preset": self.preset_name,
            "base_anchor": self.base_anchor,
            "outfit": self.outfit,
            "total_entries": len(self.entries),
            "entries": [e.to_dict() for e in self.entries],
        }


def _slug(s: str) -> str:
    return s.replace(" ", "_").replace("/", "_").lower()


def build_sheet_spec(
    character_id: str,
    base_anchor: str,
    outfit: str,
    preset: str = "soul_cinema_20",
    custom_angles: Optional[list[str]] = None,
    custom_expressions: Optional[list[str]] = None,
    custom_compositions: Optional[list[str]] = None,
    filename_prefix: str = "char",
) -> CharacterSheetSpec:
    """
    프리셋 + 앵커 → 시트 스펙 생성.

    Returns:
        CharacterSheetSpec — .entries에 파일별 프롬프트 변수 리스트 포함
    """
    p = get_preset(preset)
    angles = custom_angles if custom_angles is not None else p["angles"]
    expressions = custom_expressions if custom_expressions is not None else p["expressions"]
    compositions = custom_compositions if custom_compositions is not None else p["compositions"]

    entries: list[SheetEntry] = []
    for angle in angles:
        for expr in expressions:
            for comp in compositions:
                filename = f"{filename_prefix}_{_slug(angle)}_{_slug(expr)}_{_slug(comp)}.png"
                entries.append(SheetEntry(
                    filename=filename,
                    angle=angle,
                    expression=expr,
                    composition=comp,
                    variables={
                        "character": base_anchor,
                        "outfit": outfit,
                        "angle": angle.replace("_", " "),
                        "expression": expr.replace("_", " "),
                        "composition": comp.replace("_", " "),
                    },
                ))

    return CharacterSheetSpec(
        character_id=character_id,
        base_anchor=base_anchor,
        outfit=outfit,
        preset_name=preset,
        entries=entries,
    )
