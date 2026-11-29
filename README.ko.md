# Bug Diagnosis

버그를 설명하기 전에 명령 하나로 재현하고, 실패를 본 테스트가 통과할 때 고쳤다고 말합니다.

Bug Diagnosis는 어려운 버그, 가끔만 나는 실패, 성능 저하를 다루는 에이전트 스킬입니다. 코딩 에이전트가 흔히 하는 실수를 막습니다. 에이전트는 코드를 읽고 그럴듯한 원인 하나를 골라 고친 뒤, 버그가 실패하는 모습을 한 번도 보지 않고 고쳤다고 말합니다. 이 스킬은 먼저 **이 버그에서 실패하는 명령 하나**를 만들게 합니다. 그 뒤 모든 단계는 증거가 있어야 넘어갑니다.

[English](README.md) | 한국어

## 막아주는 문제

- 버그를 재현하기 전에 코드만 보고 원인을 짐작하는 일
- 사용자가 말한 실패가 아니라 근처의 다른 실패를 고치는 일
- 짐작을 하나씩만 시험하다가 첫 생각에 갇히는 일
- 한 실험에서 두 곳 이상을 바꿔 아무것도 배우지 못하는 일
- 실패를 먼저 보지 않고 통과만 보고 "고쳤다"고 말하는 일
- 실제 버그 패턴을 잡지 못하는 얕은 위치에 회귀 테스트를 두는 일
- 고친 뒤에도 디버그 로그를 코드에 남기는 일

## 무엇을 얻는가

| 제공 기능 | 작동 방식 | 얻는 이점 |
|---|---|---|
| 재현 명령 먼저 | 이 버그에서 실패할 수 있는 명령을 한 번 실행하기 전에는 가설을 세우지 않습니다 | 이야기가 아니라 관찰에서 시작합니다 |
| 재현 방법 10가지 | 테스트, HTTP 스크립트, 저장한 요청 재생, 퍼즈 반복, `git bisect run`, 두 버전 비교를 씁니다 | 에이전트가 쉽게 포기하지 않습니다 |
| 최소화 | 남은 요소가 모두 꼭 필요할 때까지 한 번에 하나씩 뺍니다 | 의심할 곳이 줄고 깨끗한 회귀 테스트가 남습니다 |
| 반증할 수 있는 가설 | 예측이 붙은 가설 3개에서 5개를 순위대로 씁니다 | 실험마다 무언가가 확인되거나 지워집니다 |
| 증거 장부 | 확인된 사실, 추론, 미확인을 나눠 적습니다 | 무엇이 증명됐고 무엇이 짐작인지 보입니다 |
| 실패 뒤 통과 | 올바른 위치에 실패하는 테스트를 쓰고, 고치고, 원래 재현 명령도 다시 돌립니다 | "고쳤다"는 말이 실패와 통과를 둘 다 본 뒤에만 나옵니다 |
| 사람이 하는 재현 스크립트 | 번호 붙은 안내와 시각이 찍힌 `KEY=VALUE` 결과를 냅니다 | 사람만 재현할 수 있는 버그도 같은 틀로 다룹니다 |

## 작업 흐름

**Loop → Reproduce → Minimise → Hypothesise → Probe → Fix → Close** 순서로 진행합니다.

1. 실제 코드 경로를 지나고 사용자가 말한 증상을 확인하는 명령 하나를 만듭니다.
2. 그 명령이 실패할 때까지 돌리고, 실패가 사용자가 말한 증상과 같은지 확인합니다.
3. 남은 요소가 모두 꼭 필요할 때까지 재현 사례를 줄입니다.
4. 반증할 수 있는 가설 3개에서 5개를 순위대로 쓰고 사용자에게 보여 줍니다.
5. 실험 하나에 예측 하나만 시험합니다. 임시 로그에는 표식을 붙이거나 기준 측정을 먼저 합니다.
6. 올바른 위치에 실패하는 회귀 테스트를 쓰고, 고치고, 테스트와 원래 재현 명령이 둘 다 통과하는지 봅니다.
7. 표식 붙은 로그를 지우고, 확인된 원인을 commit이나 pull request에 적습니다.

재현 명령을 만들 수 없으면 스킬은 멈춥니다. 시도한 방법을 적고, 환경 접근이나 비밀값을 가린 기록, 임시 계측 허락을 요청합니다.

## 설치

```sh
npx skills add robfold/bug-diagnosis
```

또는 저장소를 복제하고 `skills/diagnose-bug`를 사용자 skills 디렉터리로 복사합니다.

```sh
git clone https://github.com/robfold/bug-diagnosis.git
cd bug-diagnosis
mkdir -p ~/.agents/skills
cp -R skills/diagnose-bug ~/.agents/skills/
```

Codex에서만 찾게 하려면 같은 디렉터리를 `~/.codex/skills/`로 복사합니다.

## 사용

증상과 이미 아는 사실을 `$diagnose-bug`에 전달합니다.

```text
$diagnose-bug 행이 500개가 넘는 계정에서 CSV 내보내기가 빈 파일을 돌려줘. 지난주에는 됐어. 원인을 말하기 전에 이 버그에서 실패하는 명령부터 만들어 줘.
```

무언가가 깨졌거나, 오류가 나거나, 가끔 실패하거나, 느려졌다고 말해도 에이전트가 이 스킬을 스스로 고릅니다.

## 경계

- 디버거, 테스트 프레임워크, 런타임 의존성을 더하지 않습니다. 프로젝트에 이미 있는 도구를 씁니다.
- commit, 배포, 외부 시스템 write를 자동으로 하지 않습니다.
- 사용자 허락 없이 운영 환경에 계측을 넣지 않습니다.
- 실패를 본 뒤 통과를 보기 전에는 고쳤다고 말하지 않습니다.

## 출처

Matt Pocock의 MIT 프로젝트 [`mattpocock/skills`](https://github.com/mattpocock/skills)의 [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) 스킬을 다시 설계했습니다. 재현 명령 먼저, 단계 순서, 순위 붙은 반증 가능 가설, 표식 붙은 디버그 로그, 올바른 테스트 위치 규칙, 사람이 하는 재현 스크립트는 원본의 아이디어입니다. 문장, 증거 장부, 단계별 통과 조건 표, 스크립트는 새로 썼습니다.

- David J. Agans, *Debugging: The 9 Indispensable Rules for Finding Even the Most Elusive Software and Hardware Problems* (2002).
  가져온 규칙: "Make it fail", "Quit thinking and look", "Change one thing at a time", "If you didn't fix it, it ain't fixed".
- Andreas Zeller, *Why Programs Fail: A Guide to Systematic Debugging*, 2판 (2009): 디버깅의 과학적 방법과 최소화에 쓰는 delta debugging.
- [`git bisect`](https://git-scm.com/docs/git-bisect) 문서: `git bisect run`으로 하는 자동 이분 탐색.

## 라이선스

MIT. Copyright (c) 2026 Matt Pocock and Rob.
