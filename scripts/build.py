"""apps/<앱>/ 의 조각을 폴더 이름 순서로 합쳐 .well-known/ 의 확인 파일 둘을 만든다.

    apps/<앱>/assetlinks.json                  -> .well-known/assetlinks.json (안드로이드)
    apps/<앱>/apple-app-site-association.json  -> .well-known/apple-app-site-association (아이폰, 확장자 없음)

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
OUT = ROOT / ".well-known"
RELATION = "delegate_permission/common.handle_all_urls"
FINGERPRINT = re.compile(r"(?:[0-9A-F]{2}:){31}[0-9A-F]{2}")  # SHA-256, 대문자 두 자리씩 콜론으로
APP_ID = re.compile(r"[0-9A-Z]{10}\.[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+")  # Apple 팀 ID 열 글자 + 번들 ID


def fail(message):
    sys.exit(f"오류: {message}")


def pieces(name):
    """apps/*/<name> 을 폴더 이름 차례대로: (폴더 이름, 보여 줄 경로, 항목들)"""
    for part in sorted(APPS.glob(f"*/{name}")):
        where = part.relative_to(ROOT).as_posix()
        try:
            loaded = json.loads(part.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            fail(f"{where}: JSON 이 아니다 ({e})")
        if not isinstance(loaded, list) or not loaded:
            fail(f"{where}: 항목을 하나 이상 담은 배열이어야 한다")
        yield part.parent.name, where, loaded


def claim(owner, app, folder):
    """같은 앱이 두 폴더에 있으면 멈춘다"""
    if app in owner:
        fail(f"{app} 가 apps/{owner[app]} 와 apps/{folder} 에 함께 있다")
    owner[app] = folder


def android():
    """조각마다 꼴을 보고, 패키지가 두 폴더에 겹치지 않는지 보고, 항목을 차례대로 모은다"""
    items, owner = [], {}
    for folder, where, loaded in pieces("assetlinks.json"):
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
            claim(owner, package, folder)
            items.append(item)
    if not items:
        fail("apps/*/assetlinks.json 이 하나도 없다")
    return items, items


def apple():
    """조각마다 앱 ID 와 경로를 보고, 앱이 두 폴더에 겹치지 않는지 보고, 항목을 차례대로 모은다.
    경로는 그 폴더 이름으로 시작해야 한다: 한 앱이 다른 앱의 링크까지 가져가지 않게"""
    items, owner = [], {}
    for folder, where, loaded in pieces("apple-app-site-association.json"):
        for item in loaded:
            ids = item.get("appIDs") if isinstance(item, dict) else None
            if not isinstance(ids, list) or not ids or not all(isinstance(i, str) and APP_ID.fullmatch(i) for i in ids):
                fail(f"{where}: appIDs 는 <팀 ID 열 글자>.<번들 ID> 꼴이어야 한다")
            parts = item.get("components")
            if not isinstance(parts, list) or not parts:
                fail(f"{where}: components 에 경로가 하나 이상 있어야 한다")
            for c in parts:
                path = c.get("/") if isinstance(c, dict) else None
                if not isinstance(path, str) or not path.startswith(f"/{folder}/"):
                    fail(f"{where}: 경로(\"/\")는 /{folder}/ 로 시작해야 한다")
            for i in ids:
                claim(owner, i, folder)
            items.append(item)
    if not items:
        fail("apps/*/apple-app-site-association.json 이 하나도 없다")
    return items, {"applinks": {"details": items}}


def main():
    check = "--check" in sys.argv[1:]
    for name, part, collect in (("assetlinks.json", "assetlinks.json", android),
                                ("apple-app-site-association", "apple-app-site-association.json", apple)):
        items, merged = collect()
        text = json.dumps(merged, indent=2, ensure_ascii=False) + "\n"
        out = OUT / name
        if check:
            now = out.read_text(encoding="utf-8") if out.exists() else None
            if now != text:
                fail(f".well-known/{name} 이 apps/*/{part} 을 합친 것과 다르다. python scripts/build.py 로 다시 만들어 함께 커밋한다")
            print(f"ok: .well-known/{name} 이 조각 {len(items)}개를 합친 것과 같다")
            continue
        OUT.mkdir(exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print(f"만들었다: .well-known/{name} (항목 {len(items)}개)")


if __name__ == "__main__":
    main()
