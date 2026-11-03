# archi142857.github.io

`https://archi142857.github.io/` 맨 위 주소에 있어야 하는 파일을 두는 저장소입니다. 웹 앱과 앱 코드는 [tt-wizard](https://github.com/Archi142857/tt-wizard) 저장소에 있습니다.

## 앱 링크 확인 파일

[TT Wizard](https://archi142857.github.io/tt-wizard/)에서 공유한 시간표 링크(`https://archi142857.github.io/tt-wizard/#t=…`)를 누르면, 앱이 깔린 안드로이드 폰에서는 브라우저 대신 앱이 바로 열립니다(Android App Links). 안드로이드는 앱을 설치할 때 이 주소의 `/.well-known/assetlinks.json`을 받아 보고, 이 주소의 링크를 열어도 되는 앱인지 확인합니다.

- `.well-known/assetlinks.json`: 패키지 `com.ttwizard.app`과 서명 인증서의 SHA-256 지문 둘입니다. 앞은 Google Play 앱 서명 키(Play에서 받은 앱), 뒤는 업로드 키(직접 설치한 출시 빌드)입니다. 지문은 공개해도 되는 값입니다.
- `.nojekyll`: 빈 파일입니다. 없으면 GitHub Pages가 점으로 시작하는 `.well-known` 폴더를 올리지 않습니다.

GitHub Pages에서 tt-wizard 같은 프로젝트 저장소는 `/tt-wizard/` 아래에 올라가서 맨 위 주소에 파일을 둘 수 없습니다. 맨 위 주소는 이름이 `archi142857.github.io`인 이 저장소만 쓸 수 있어서 따로 만들었습니다.

이 파일이 없거나 지문이 맞지 않아도 링크는 브라우저에서 웹 앱으로 열리고, 거기서 시간표를 넣을 수 있습니다.

## 바꿀 때

- **앱을 더할 때**: `assetlinks.json` 배열에 그 앱의 패키지 이름과 지문을 담은 항목을 하나 더 넣습니다. 앱이 여는 경로(TT Wizard는 `/tt-wizard/`)는 앱의 매니페스트가 정하므로 앱마다 겹치지 않게 둡니다.
- **서명 키가 바뀔 때**(Play 앱 서명 키 업그레이드, 업로드 키 재설정): 지문을 고칩니다. 지문은 Play Console > Protected with Play > Play Store protection > Manage Play app signing에 있습니다.
- **iOS 앱을 낼 때**: `.well-known/apple-app-site-association`(확장자 없음)을 더합니다. 내용은 tt-wizard의 [docs/app.md](https://github.com/Archi142857/tt-wizard/blob/main/docs/app.md) '시간표 링크로 앱 열기'에 있습니다.
- **사용자 지정 도메인**: 이 저장소에 도메인을 걸면 `/tt-wizard/`를 포함한 모든 프로젝트 사이트가 그 도메인으로 옮겨 가서 앱 링크 확인이 깨집니다. 걸기 전에 앱의 링크 설정과 이 파일을 새 도메인에 맞춰 함께 옮깁니다.

## 확인

푸시하고 1~2분 뒤 [assetlinks.json](https://archi142857.github.io/.well-known/assetlinks.json)이 열리면 올라간 것입니다. Google이 읽은 내용은 [Digital Asset Links API](https://digitalassetlinks.googleapis.com/v1/statements:list?source.web.site=https://archi142857.github.io&relation=delegate_permission/common.handle_all_urls)로 볼 수 있습니다. 앞의 두 지문이 함께 나오면 맞습니다.
