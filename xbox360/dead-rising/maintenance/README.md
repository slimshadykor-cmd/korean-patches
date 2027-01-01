# 데드라이징 한글패치 1.0 수정 자료

게임을 설치하려면 **[DeadRising.zip 하나만 받으세요](https://github.com/slimshadykor-cmd/korean-patches/releases/download/dead-rising-v1.0/DeadRising.zip)**. [설치 방법](../README.md)

## 패치를 수정할 때

[수정용 원본 ZIP](https://github.com/slimshadykor-cmd/korean-patches/raw/main/xbox360/dead-rising/maintenance/DeadRising-source-1.0.zip)을 새 폴더에 풀고 위의 `DeadRising.zip`을 압축 상태로 `Prepare.ps1` 옆에 두세요. 1.0 배포본은 [저장소의 고정된 사본](https://github.com/slimshadykor-cmd/korean-patches/raw/26d6b0890c980d35776e12e2b5db6e6fd4578744/xbox360/dead-rising/DeadRising.zip)에서도 받을 수 있습니다.

Windows x64에서 PowerShell 7과 .NET Framework 4.8 컴파일러를 사용합니다. 압축을 푼 폴더에서 다음 명령을 실행하세요.

```powershell
.\Prepare.ps1
.\Rebuild.ps1 -FromSource
```

1. `Prepare.ps1`은 1.0 배포 ZIP과 설치기의 SHA-256을 확인하고 설치기를 실행하지 않은 채 `Payload.zip`과 `KR.bin`을 복원합니다. 같은 이름의 다른 파일이 있으면 중단합니다.
2. `Rebuild.ps1 -FromSource`는 자막 도우미와 실행기를 다시 컴파일하고 설치기를 `SourceBuild`에 만듭니다. 설치기만 다시 만들려면 `Rebuild.ps1`을 사용하세요. 결과는 `ReleaseBuild`에 생깁니다. 기존 빌드 폴더는 덮어쓰지 않습니다.
3. 설치기는 컴파일 시점에 따라 해시가 달라질 수 있습니다. 스크립트가 내장한 두 리소스를 원본과 대조합니다. 배포할 때는 설치 안내와 라이선스를 포함하고 수정한 파일의 해시를 새로 계산하세요.

| 수정할 부분 | 파일 |
|---|---|
| 설치 화면과 한글 ISO 생성 | `Setup.cs`, `KoreanImage.cs` |
| 실행 옵션과 측정 | `Play.cs`, `DrMeasurement.cs` |
| NPC와 안내방송 자막 | `Subtitles/` 아래 C# 파일 12개 |
| 한글 데이터와 글자 폭 | `Messages/`, `RebuildDelta.py` |
| 전용 제니아 | `Xenia/`의 변경 파일 13개, 기준 목록과 검사 코드 |
| 검증 | `Verification/`, `VerifyPlan.cs`, `ValidateUI.cs`, `WholeLines.cs` |

### 한글 데이터와 제니아를 수정할 때

- 한글 데이터를 다시 계산할 때만 본인이 보유한 한국 정발판 원본 ISO와 Python 3, NumPy가 필요합니다. `python RebuildDelta.py "원본 ISO 경로" "새 결과 폴더"`로 생성한 `Build/KR.bin`을 확인하세요. 수정 후에는 패치 데이터와 출력 ISO의 해시 참조도 갱신해야 합니다.
- 제니아를 변경할 때는 [Xenia Canary 기준 커밋](https://github.com/xenia-canary/xenia-canary/tree/e589269962999b2defd862ced3cdfc0dd0f7dd17)을 하위 모듈과 함께 새로 준비하세요. `Xenia/base.json`에 기록한 원본 파일을 확인한 뒤 `Xenia/src`를 소스 루트의 `src`에 같은 경로로 복사합니다. [해당 버전의 빌드 안내](https://github.com/xenia-canary/xenia-canary/blob/e589269962999b2defd862ced3cdfc0dd0f7dd17/docs/building.md)를 참고하세요. 전용 제니아 재컴파일은 위의 설치기 빌드에 포함되지 않습니다.
- 제니아 실행 파일이나 글꼴 등 실행 구성을 바꾼 경우 `Payload.zip`과 소스 및 스크립트의 관련 해시를 함께 갱신하세요. `Prepare.ps1`은 원본 1.0 전용입니다.

`SHA256.txt`는 수정용 ZIP 내부의 파일 목록입니다. 설치용 원본 ZIP의 SHA-256은 `57cca29132e47c0fede538597f4e12e89b6053e61e13c48ff98ea66f97138ac5`입니다. 게임 원본, 세이브, 개인 로그, 구버전 설치기, 빌드 도구는 수정 자료에서 제외했습니다.

## 보관본 확인

- 수정용 ZIP은 2,425,835바이트이며 파일은 76개입니다.
- 수정용 ZIP의 SHA-256은 `84e8a3fabbc6972c0371a2971d28c06401481d8c227a99495492dd5c0cedd27d`입니다.
- 새 폴더에서 배포 리소스 복원, 설치기 빌드 두 가지와 내장 리소스 해시 확인을 마쳤습니다. 두 결과 모두 버전 1.0이고 실행 구성 파일은 14개입니다. 이 보관 작업에서는 게임 실행과 전용 제니아 재컴파일을 하지 않았습니다.
