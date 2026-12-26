# 컨뎀드: 크리미널 오리진 한글패치

Xbox 360 · 한글화 **슬림쉐이디**

## 다운로드

| 사용 환경 | 다운로드 | 선택 기준 |
| --- | --- | --- |
| Xenia | **[v1.6 통합판](https://github.com/slimshadykor-cmd/condemned-korean-patch-/releases/download/v1.6/Condemned_v1.6.zip)** | 로딩 중 휴대폰 애니메이션 및 A 버튼 대기 개선 |
| Xenia 이전 버전 | **[v1.5 통합 검수판](https://github.com/slimshadykor-cmd/condemned-korean-patch-/releases/download/v1.5/Condemned_v1.5.zip)** | 보고서 읽기 대기와 최신 문구 수정 포함 |
| Xbox 360 실기 또는 기존 버전 이용자 | **[v1.3 이전 공개판](https://github.com/slimshadykor-cmd/condemned-korean-patch-/releases/download/v1.3/Condemned_v1.3.zip)** | 설치기에서 Xbox 360 실기용 또는 Xenia용 선택 |

[v1.6 릴리스 안내](https://github.com/slimshadykor-cmd/condemned-korean-patch-/releases/tag/v1.6) · [ZIP SHA-256](https://github.com/slimshadykor-cmd/condemned-korean-patch-/releases/download/v1.6/SHA256SUMS_v1.6.txt)

릴리스의 **Condemned_v1.6.zip**을 받으세요. GitHub가 자동으로 생성하는 Source code는 설치용이 아닙니다.

**v1.6는 Xenia용입니다.** 게임 실행 파일에 대기 기능을 통합했으므로 Xbox 360 실기 등 다른 환경에서는 실행되지 않을 수 있습니다. 별도의 Xenia 설정 파일이나 패치 TOML은 생성하지 않습니다.

**실기에서는 v1.3의 Xbox 360 실기용 옵션을 선택하세요.** 원본 실행 파일을 유지하거나 복원하며 도전 과제 설명은 영어로 나올 수 있습니다. 수정된 게임을 실행할 수 있는 환경이 필요합니다. 다른 에뮬레이터에서의 호환성은 확인되지 않았습니다.

세 버전 모두 지원 원본 ISO에 바로 적용할 수 있습니다. 이전 버전을 먼저 설치할 필요가 없습니다.

## v1.6 설치

1. 게임과 Xenia를 종료하고 ZIP 전체를 새 폴더에 풉니다.
2. 시험에 참여했다면 `patches`에서 컨뎀드 ReadWait Test2 및 Probe TOML만 폴더 밖으로 옮깁니다. 다른 패치는 그대로 두세요.
3. `RUN_PATCH.bat`를 실행하고 지원 ISO를 선택합니다.
4. 새 저장 위치를 지정합니다. 기본 파일명은 `Condemned_v1.6.iso`입니다. 원본은 유지되며 정상 완료 시 임시 파일은 자동으로 정리됩니다.
5. Xenia에서 새 ISO를 실행합니다. 콘솔 언어는 English 또는 Korean으로 설정하세요.

지원 입력은 확인된 영문 원본 ISO와 Xenia용 v1.3, v1.3 Review, v1.4, v1.4 UI Test, v1.4 ReadTest2, v1.5, v1.5 LoopTest, v1.5 StartLoop 및 기존 v1.6 통합판입니다. v1.3 실기용 ISO에서 전환할 때는 원본을 사용하세요.

## v1.6 변경 사항

- 로딩 보고서에서 A 버튼을 기다리는 동안 휴대폰 키패드와 수신 표시 애니메이션이 반복됩니다.
- 패드가 연결돼 있으면 A 버튼을 새로 눌렀다 놓아 진행합니다. 안내가 로딩 완료 전에 나타날 수 있습니다. 패드가 감지되지 않거나 보고서 화면을 찾지 못하면 자동으로 진행할 수 있습니다.
- 시작 화면에 버튼 아이콘과 ‘스타트 버튼을 눌러주세요’를 표시하고, 메인 화면에 v1.6을 표시합니다.
- 이전 버전의 자막, 도움말, 통계 및 도전 과제 한글화를 포함합니다.

[지원 환경 및 v1.3 설치 안내](https://github.com/slimshadykor-cmd/condemned-korean-patch-) · [v1.3 릴리스](https://github.com/slimshadykor-cmd/condemned-korean-patch-/releases/tag/v1.3) · [v1.2 기록](https://github.com/slimshadykor-cmd/condemned-korean-patch-/releases/tag/v1.2) · [v1.1 기록](https://github.com/slimshadykor-cmd/condemned-korean-patch-/releases/tag/v1.1) · [Xbox 360 목록으로](../README.md)
