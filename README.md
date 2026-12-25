# 안전보건 법령 검색

산업안전보건 법령의 조문을 단어, 현장 용어, 조문 번호로 찾고 점검표로 정리하는 웹앱입니다. 별도 빌드 없이 정적 파일로 동작합니다.

## 실행

`laws.json`을 불러와야 하므로 파일을 직접 열지 말고 웹 서버로 실행하세요.

```bash
python3 -m http.server 8000
```

브라우저에서 http://localhost:8000 을 엽니다. GitHub Pages 같은 정적 호스팅에도 그대로 올릴 수 있습니다.

## 구성

| 경로 | 내용 |
|---|---|
| `index.html` | 화면, 스타일, 검색·보관함·문서 기능 |
| `laws.json` | 조문 데이터 (`scripts/build.py`가 생성) |
| `meta.json` | 법령 이름, 시행일, 원문 주소 (`scripts/build.py`가 생성) |
| `source/` | 법령 원문 Markdown |
| `scripts/build.py` | 원문을 앱 데이터로 변환 |
| `tests/smoke.py` | 화면 동작 시험 (Playwright와 Chrome 필요) |

## 실행 환경에 따른 차이

| 기능 | Claude 아티팩트 | 일반 웹 서버 |
|---|---|---|
| 검색, 조문 보기, 점검표 | 사용 가능 | 사용 가능 |
| 저장 위치 | 사용자별 개인 저장소 | 해당 브라우저(localStorage) |
| CSV 내려받기 | 사용 가능 | 버튼 숨김 (표 복사는 가능) |
| Claude로 정리, 위험성평가표 초안, 요약 | `sample` 기능을 선언하면 사용 가능 | 버튼 숨김 |

## 수록 범위

- 산업안전보건법, 시행령, 시행규칙, 산업안전보건기준에 관한 규칙
- 중대재해 처벌 등에 관한 법률, 시행령
- 고용노동부 고시 24건
- 별표와 서식은 제목과 원문 파일 링크만 있고, 부칙은 없습니다.

## 법령 갱신

2026-12-25 기준 자료이며 자동으로 갱신되지 않습니다.

1. `source/`의 원문을 새 버전으로 바꿉니다. 시행일이 미래인 버전을 현행으로 쓰지 않도록 주의합니다.
2. `scripts/build.py`에서 시행일 표시(`META`), 조문별 시행일(`eff`), 시행 예정본(`act_2701.md`, `act_2704.md`) 처리를 고칩니다. 이 부분은 2026-12-25 상황에 맞춰 직접 적은 값입니다.
3. `python3 scripts/build.py`를 실행합니다.

## 출처

- 원문 자료: [legalize-kr/legalize-kr](https://github.com/legalize-kr/legalize-kr), [legalize-kr/admrule-kr](https://github.com/legalize-kr/admrule-kr) (국가법령정보센터 공개 자료)
- 공식 원문: [국가법령정보센터](https://www.law.go.kr)

법적 판단이나 제출 문서에는 국가법령정보센터의 현행 원문을 다시 확인하세요.
