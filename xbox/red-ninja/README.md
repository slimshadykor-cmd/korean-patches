# 레드닌자 한글패치 v1.5

**[한글패치 ZIP 다운로드](https://github.com/slimshadykor-cmd/korean-patches/releases/download/red-ninja-v1.5/RedNinja.zip)** · [배포 페이지](https://github.com/slimshadykor-cmd/korean-patches/releases/tag/red-ninja-v1.5) · [Xbox 목록으로](../README.md)

**한글화 슬림쉐이디 · Xbox 미국·유럽판 · Windows 10/11 64비트용**

**Red Ninja: End of Honor**의 메뉴와 자막을 한국어로, 음성을 일본어로 적용합니다. 원본 게임은 그대로 두고 한글판 XISO를 새로 만듭니다. 다음부터는 xemu에서 한글판 파일을 바로 여세요.

## 준비물

- 본인이 보유한 Xbox 미국·유럽판 원본 XISO 1개(2,046,754,816바이트)
- Windows 10 또는 11 64비트와 .NET Framework 4.8
- ZIP을 푼 뒤 한글판 파일을 저장할 드라이브에 여유 공간 2.2GB 이상
- 게임을 실행할 xemu 환경

게임 원본과 xemu는 패치에 포함되어 있지 않습니다.

## 처음 적용할 때

1. **레드닌자 한글패치.zip**(`RedNinja.zip`)을 내려받아 새 폴더에 압축을 풉니다.
2. **`레드닌자 한글패치.exe`**를 더블클릭합니다. 패치 데이터는 실행 파일에 들어 있습니다.
3. **파일 선택**을 눌러 원본 XISO를 고릅니다. 원본이 `.7z`나 `.zip`으로 압축되어 있다면 먼저 풀고 그 안의 `.iso`를 선택하세요.
4. **한글판 저장**을 눌러 저장할 위치와 새 파일 이름을 정합니다. 기본 이름은 `레드닌자 한글판.iso`입니다.
5. **저장과 검증을 마쳤습니다**가 표시되면 xemu에서 새로 만든 파일을 엽니다. Xbox 시스템 언어는 **English**로 설정하세요.

## 자주 묻는 질문

**어떤 파일을 받으면 되나요?**  
배포 페이지에서 **레드닌자 한글패치.zip**만 받으세요. 다운로드 폴더에서는 `RedNinja.zip`으로 보입니다. ZIP에는 실행 파일과 `사용법.txt`가 들어 있습니다. GitHub가 자동으로 생성하는 **Source code**는 설치에 필요하지 않습니다.

**원본 검사에서 멈추면 어떻게 하나요?**  
Xbox 미국·유럽판의 수정하지 않은 XISO인지 확인하세요. 다른 기종이나 이미 패치한 파일은 지원하지 않습니다. 크기가 같아도 내용이 다르면 검사를 통과하지 않습니다.

**어디에 저장되나요?**  
예를 들어 **한글판 저장**에서 `D:\Games`를 고르고 이름을 그대로 두면 `D:\Games\레드닌자 한글판.iso`가 생깁니다. 같은 이름의 파일이 있으면 다른 이름을 선택하세요. 원래 게임으로 돌아가려면 xemu에서 원본 XISO를 다시 열면 됩니다.

## 확인한 범위

미국·유럽판 원본으로 한글판을 만들고 저장한 파일 전체의 SHA-256을 독립적으로 계산한 v1.5 결과와 대조했습니다. 원본 보존, 잘못된 입력 거부, 작업 취소 후 임시 파일 정리도 확인했습니다. 이 버전의 xemu 실행과 게임 진행은 확인하지 않았습니다.

## 다운로드 파일 확인

- `RedNinja.zip` · 408,081,956바이트(약 389MiB)
- SHA-256 `16f8e0a86efa503f0cfccf1eee27ca126788b5c04d0c42aeb829109b982e46b2`
- [SHA256SUMS.txt 받기](https://github.com/slimshadykor-cmd/korean-patches/releases/download/red-ninja-v1.5/SHA256SUMS.txt)

<details>
<summary>원본과 완성된 게임 파일의 SHA-256 확인값</summary>

| 구분 | 크기(바이트) | SHA-256 |
| --- | ---: | --- |
| 원본 XISO | 2,046,754,816 | `a11b2e7fd7b641a6b7f2c9b74388b5aa15149337208387dd37e3ce5ceec19dfa` |
| 한글판 XISO | 2,051,596,288 | `7d74a2f7fb76f3f49a0a29187fca61ee76ceb94feb0ca965575935658c6f9108` |

</details>

비공식 한글패치입니다. 본인이 보유한 게임에 개인용으로 사용해 주세요. 게임의 권리는 각 권리자에게 있습니다.
