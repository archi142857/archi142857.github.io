# archi142857.github.io

`https://archi142857.github.io/` 맨 위 주소에 있어야 하는 파일을 두는 저장소입니다. 지금은 앱 링크 확인 파일만 있습니다.

## 앱

| 앱 | 폴더 | 패키지 | 앱으로 여는 링크 | 코드 |
| --- | --- | --- | --- | --- |
| TT Wizard | [apps/tt-wizard](apps/tt-wizard/) | `com.ttwizard.app` | `/tt-wizard/` | [tt-wizard](https://github.com/Archi142857/tt-wizard) |

앱마다 `apps/<폴더>/`에 그 앱 몫의 확인 파일 조각(안드로이드 `assetlinks.json`, 아이폰 `apple-app-site-association.json`)과 설명(`README.md`)을 둡니다. 폴더 이름은 그 앱이 여는 링크 경로와 같게 씁니다.

## 앱 링크 확인 파일

앱에서 공유한 링크를 누르면, 앱이 깔린 폰에서는 브라우저 대신 앱이 바로 열립니다(Android App Links, iOS Universal Links). 폰은 이 주소의 링크를 열어도 되는 앱인지 확인 파일로 봅니다. 안드로이드는 앱을 설치할 때 `/.well-known/assetlinks.json`을 받아 보고, 아이폰은 Apple이 받아 둔 `/.well-known/apple-app-site-association`을 봅니다. 읽는 자리가 이렇게 하나씩 정해져 있어서, 앱이 여럿이어도 앱마다 나눠 둔 조각을 합쳐 파일 하나로 만듭니다.

- `.well-known/assetlinks.json`: 안드로이드가 읽는 파일입니다. `apps/*/assetlinks.json`을 폴더 이름 순서로 합친 것이라 직접 고치지 않습니다.
- `.well-known/apple-app-site-association`: 아이폰이 읽는 파일입니다(확장자가 없어야 합니다). `apps/*/apple-app-site-association.json`을 같은 방식으로 합친 것이라 직접 고치지 않습니다.
- `apps/<폴더>/assetlinks.json`: 그 앱의 패키지 이름과 서명 인증서의 SHA-256 지문입니다. 지문은 공개해도 되는 값입니다.
- `apps/<폴더>/apple-app-site-association.json`: Apple 개발자 팀 ID를 붙인 번들 ID와 앱으로 열 경로입니다. 팀 ID도 공개해도 되는 값입니다(아이폰 앱 안에 들어 있습니다).
- `scripts/build.py`: 조각을 합쳐 `.well-known/`의 두 파일을 만듭니다. `--check`를 붙이면 만들지 않고 맞는지만 봅니다(파이썬 표준 라이브러리만 씁니다).
- `.github/workflows/check.yml`: 푸시할 때마다 `scripts/build.py --check`를 돌립니다. 조각만 고치고 다시 만들지 않았거나 지문, 앱 ID, 경로의 꼴이 틀리면 빨간불이 뜹니다.
- `.nojekyll`: 빈 파일입니다. 없으면 GitHub Pages가 점으로 시작하는 `.well-known` 폴더를 올리지 않습니다.

GitHub Pages에서 프로젝트 저장소는 `/tt-wizard/`처럼 저장소 이름 아래에 올라가서 맨 위 주소에 파일을 둘 수 없습니다. 맨 위 주소는 이름이 `archi142857.github.io`인 이 저장소만 쓸 수 있어서 따로 만들었습니다. 같은 까닭으로 이 저장소 맨 위에는 다른 저장소 이름과 같은 폴더를 만들지 않습니다(그 프로젝트 사이트 주소와 겹칩니다). 앱 폴더를 `apps/` 아래에 두는 것도 그래서입니다.

확인 파일이 없거나 지문이 맞지 않아도 링크는 브라우저에서 웹으로 열립니다.

## 앱을 더할 때

1. 앱의 매니페스트에서 앱으로 열 링크 경로를 다른 앱과 겹치지 않게 정합니다(intent-filter의 `android:autoVerify="true"`, `android:host="archi142857.github.io"`, `android:path`나 `android:pathPrefix`).
2. `apps/<그 경로 이름>/`을 만들고 `assetlinks.json`과 `README.md`를 둡니다. `assetlinks.json`은 아래 꼴이고, 지문은 Play 앱 서명 키와 업로드 키 둘을 넣습니다.
3. 아이폰 앱도 있으면 `apple-app-site-association.json`도 둡니다. `appIDs`는 `<팀 ID>.<번들 ID>`이고, `components`의 경로(`/`)는 그 폴더 이름으로 시작해야 합니다. 앱의 권한 파일에는 `applinks:archi142857.github.io`를 넣습니다.
4. `python scripts/build.py`로 `.well-known/`의 파일을 다시 만들고, 위 표에 한 줄을 더해 함께 커밋합니다.

```json
[
  {
    "relation": [
      "delegate_permission/common.handle_all_urls"
    ],
    "target": {
      "namespace": "android_app",
      "package_name": "<패키지 이름>",
      "sha256_cert_fingerprints": [
        "<Play 앱 서명 키 SHA-256>",
        "<업로드 키 SHA-256>"
      ]
    }
  }
]
```

```json
[
  {
    "appIDs": [
      "<팀 ID>.<번들 ID>"
    ],
    "components": [
      {
        "/": "/<폴더>/",
        "#": "<앱으로 열 # 뒤의 꼴>"
      }
    ]
  }
]
```

## 바꿀 때

- **서명 키가 바뀔 때**(Play 앱 서명 키 업그레이드, 업로드 키 재설정): 그 앱 폴더의 `assetlinks.json`을 고치고 `python scripts/build.py`를 돌립니다. Play 앱 서명 키 지문은 Play Console > Protected with Play > Play Store protection > Manage Play app signing에 있습니다.
- **Apple 개발자 팀이 바뀔 때**(앱을 다른 계정으로 옮길 때): 그 앱 폴더의 `apple-app-site-association.json`에서 팀 ID를 고치고 `python scripts/build.py`를 돌립니다. 아이폰은 고친 파일을 하루쯤 뒤에, 이미 깔린 앱은 일주일쯤 뒤에 다시 봅니다.
- **사용자 지정 도메인**: 이 저장소에 도메인을 걸면 모든 프로젝트 사이트가 그 도메인으로 옮겨 가서 앱 링크 확인이 깨집니다. 걸기 전에 앱들의 링크 설정과 이 파일을 새 도메인에 맞춰 함께 옮깁니다.

## 확인

푸시하고 1~2분 뒤 [assetlinks.json](https://archi142857.github.io/.well-known/assetlinks.json)이 열리면 올라간 것입니다. Google이 읽은 내용은 [Digital Asset Links API](https://digitalassetlinks.googleapis.com/v1/statements:list?source.web.site=https://archi142857.github.io&relation=delegate_permission/common.handle_all_urls)로 볼 수 있습니다. 앱마다 넣은 지문이 모두 나오면 맞습니다. 아이폰 몫은 [apple-app-site-association](https://archi142857.github.io/.well-known/apple-app-site-association)이고, Apple이 받아 둔 내용은 [Apple의 사본](https://app-site-association.cdn-apple.com/a/v1/archi142857.github.io)에서 볼 수 있습니다(푸시한 뒤 하루까지 걸릴 수 있습니다).
