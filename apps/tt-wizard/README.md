# TT Wizard

- 앱: [TT Wizard](https://archi142857.github.io/tt-wizard/), 코드 [tt-wizard](https://github.com/Archi142857/tt-wizard)
- 패키지: `com.ttwizard.app`
- 앱으로 여는 링크: `https://archi142857.github.io/tt-wizard/` 하나입니다. 공유한 시간표 링크(`…/tt-wizard/#t=…`)가 이 주소이고, `#` 뒤는 보지 않습니다. 같은 사이트의 다른 페이지(처리방침, 문의 등)는 앱이 깔려 있어도 브라우저로 엽니다. 정하는 곳은 tt-wizard의 `app/android/app/src/main/AndroidManifest.xml`(`android:path="/tt-wizard/"`)입니다.

## 지문

이 폴더의 `assetlinks.json`에 이 차례로 들어 있습니다.

| 차례 | 키 | 서명하는 앱 | 앞자리 |
| --- | --- | --- | --- |
| 1 | Google Play 앱 서명 키 | Play에서 받은 앱 | `D0:52:8D` |
| 2 | 업로드 키 | 직접 설치한 출시 빌드(tt-wizard의 release 워크플로가 만든 AAB) | `7A:E8:89` |

- Play 앱 서명 키는 Google이 만들어 Play 안에 두는 키입니다. Play Console > Protected with Play > Play Store protection > Manage Play app signing에서 봅니다.
- 업로드 키 지문은 tt-wizard의 release 워크플로 실행 화면 요약(Summary)에도 나옵니다.
- Actions의 디버그 APK는 실행마다 다른 디버그 키로 서명되어 넣지 않습니다. 디버그 앱으로 링크를 열려면 기기의 설정 > 앱 > TT Wizard > 기본으로 열기에서 링크를 손으로 켭니다.
- iOS는 아직 없습니다. 내게 되면 Apple 개발자 팀 ID로 `apple-app-site-association` 조각을 이 폴더에 더합니다.
