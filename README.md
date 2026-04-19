# odd-character-sheet

**Character reference sheet spec generator** for Soul Cinema / Higgsfield workflows.

실제 이미지 생성은 각 프로젝트의 엔진(Imagen/Gemini 등)이 담당하고,
이 모듈은 **어떤 각도 × 표정 × 포즈**를 찍을지 정의하는 스펙만 만든다.

## 설치

```bash
pip install git+https://github.com/storm-credit/odd-character-sheet.git
```

## 사용법

### CLI

```bash
# 프리셋 목록
odd-character-sheet list-presets

# 시트 스펙 생성
odd-character-sheet build \
  --character KR-02/female \
  --anchor "late-teen girl, large round eyes, soft jawline, soft dark circles" \
  --outfit "oversized dark navy hoodie, black leggings, white socks" \
  --preset soul_cinema_20 \
  --out outputs/KR-02/characters/base/sheet.yaml
```

### Python API

```python
from odd_character_sheet import build_sheet_spec

spec = build_sheet_spec(
    character_id="KR-02/female",
    base_anchor="late-teen girl, large round eyes",
    outfit="oversized dark navy hoodie, black leggings",
    preset="soul_cinema_54",
)

# 엔진 호출용 loop
for entry in spec.entries:
    prompt = render_with_your_engine(entry.variables)
    save_image(prompt, outdir / entry.filename)

# 매니페스트 저장
import yaml
(outdir / "sheet.yaml").write_text(
    yaml.safe_dump(spec.manifest, allow_unicode=True),
)
```

## 프리셋

### `soul_cinema_20`
최소 세트 — 5각도 × 4표정 × 1구도 = 20장

### `soul_cinema_54`
확장 세트 — 7각도 × 7표정 × 3구도 (이미 3 이상 겹침 제거 정책)

### 사용자 정의
`build_sheet_spec(custom_angles=[...], custom_expressions=[...])` 로 완전 커스텀 가능.

## 같이 쓰면 좋은 모듈
- [`odd-prompts`](https://github.com/storm-credit/odd-prompts) — entry.variables를 Jinja 템플릿에 주입

## 라이선스
MIT
