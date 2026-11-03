"""apps/<앱>/assetlinks.json 조각을 폴더 이름 순서로 합쳐 .well-known/assetlinks.json 을 만든다.

    python scripts/build.py          # 만든다
    python scripts/build.py --check  # 만들지 않고, 지금 파일이 조각을 합친 것과 같은지만 본다(푸시 때 Actions 가 돌린다)

표준 라이브러리만 쓴다.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPS = ROOT / "apps"
OUT = ROOT / ".well-known" / "assetlinks.json"
RELATION = "delegate_permission/common.handle_all_urls"
FINGERPRINT = re.compile(r"(?:[0-9A-F]{2}:){31}[0-9A-F]{2}")  # SHA-256, 대문자 두 자리씩 콜론으로


def fail(message):
    sys.exit(f"오류: {message}")


def statements():
    """조각마다 꼴을 보고, 패키지가 두 폴더에 겹치지 않는지 보고, 항목을 차례대로 모은다"""
    items, owner = [], {}
    parts = sorted(APPS.glob("*/assetlinks.json"))
    if not parts:
        fail("apps/*/assetlinks.json 이 하나도 없다")
    for part in parts:
        where = part.relative_to(ROOT).as_posix()
        try:
            loaded = json.loads(part.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            fail(f"{where}: JSON 이 아니다 ({e})")
        if not isinstance(loaded, list) or not loaded:
            fail(f"{where}: 항목을 하나 이상 담은 배열이어야 한다")
        for item in loaded:
            target = item.get("target") if isinstance(item, dict) else None
            if not isinstance(target, dict) or RELATION not in (item.get("relation") or []):
                fail(f"{where}: relation 에 {RELATION} 가 있고 target 이 있어야 한다")
            package = target.get("package_name")
            prints = target.get("sha256_cert_fingerprints")
            if target.get("namespace") != "android_app" or not isinstance(package, str) or not package:
                fail(f"{where}: namespace 는 android_app, package_name 이 있어야 한다")
            if not isinstance(prints, list) or not prints or not all(isinstance(p, str) and FINGERPRINT.fullmatch(p) for p in prints):
                fail(f"{where}: 지문은 AA:BB:… 꼴(대문자 두 자리 32쌍)이어야 한다")
            if package in owner:
                fail(f"{package} 가 apps/{owner[package]} 와 apps/{part.parent.name} 에 함께 있다")
            owner[package] = part.parent.name
            items.append(item)
    return items


def main():
    items = statements()
    text = json.dumps(items, indent=2, ensure_ascii=False) + "\n"
    if "--check" in sys.argv[1:]:
        now = OUT.read_text(encoding="utf-8") if OUT.exists() else None
        if now != text:
            fail(".well-known/assetlinks.json 이 apps/*/assetlinks.json 을 합친 것과 다르다. python scripts/build.py 로 다시 만들어 함께 커밋한다")
        print(f"ok: .well-known/assetlinks.json 이 조각 {len(items)}개를 합친 것과 같다")
        return
    OUT.parent.mkdir(exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"만들었다: .well-known/assetlinks.json (항목 {len(items)}개)")


if __name__ == "__main__":
    main()
