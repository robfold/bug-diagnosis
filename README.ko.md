# make-it-fail

[English](README.md) · 한국어

예전 이름은 `bug-diagnosis`입니다.

원인을 설명하기 전에 명령 하나로 버그를 재현합니다. 수정은 빨강 뒤 초록이 나오는 테스트로 증명합니다. 어려운 버그, 간헐 실패, 성능 저하에 쓰는 스킬입니다. 코딩 에이전트는 이런 버그에서 코드를 읽고 그럴듯한 첫 원인을 고릅니다. 그리고 실패를 한 번도 보지 않고 고쳤다고 말하기 쉽습니다.

- **명령 없이는 이론도 없습니다.** 에이전트는 원인을 말하기 전에 이 버그에서 빨개지는 명령 하나를 먼저 만듭니다.
- **실패를 기다리지 않고 일으킵니다.** 알려진 상태에서 시작하고 입력을 고정합니다. 데이터, 시간, 난수, 환경, 실행 순서가 대상입니다. 간헐 버그는 반복과 부하로 재현율을 올립니다.
- **남은 요소는 모두 꼭 필요한 것입니다.** 조건을 하나씩, 또는 절반씩 빼서 사례를 줄입니다. 정상 판과 실패 판이 있으면 둘의 차이를 이분 탐색합니다.
- **가설은 예측입니다.** 순위를 매긴 반증 가능 가설 3개에서 5개를 씁니다. 각 가설은 지금까지의 관찰을 모두 설명합니다. 실험 하나에 변경 하나로 시험합니다.
- **"고쳤다"는 양쪽으로 증명합니다.** 테스트가 빨갛다가 수정으로 초록이 됩니다. 수정을 빼면 다시 빨개지고, 되돌려 넣으면 다시 초록이 됩니다.
- **다시 시도하기 전에 후보 둘을 적습니다.** 명령이 실패하면 원인 후보 둘과 둘을 가를 명령 하나를 먼저 씁니다.
- **모든 주장에 꼬리표를 답니다.** 진단 노트의 줄마다 확인됨, 추론, 미확인 중 하나를 붙입니다.

## 생김새

```
문제 진술 (먼저 10분 빠른 살펴보기)
→ 루프: 이 버그에서 빨개질 수 있는 명령 하나
→ 실패 일으키기: 알려진 상태, 고정한 입력
→ 줄이기: 남은 요소는 모두 꼭 필요한 것
→ 가설: 3개에서 5개, 순위, 예측 포함
→ 확인: 실험 하나에 변경 하나
→ 수정: 빨강 → 초록 → 수정 빼기: 빨강 → 되돌리기: 초록
→ 진단 노트: 확인됨 / 추론 / 미확인, 읽어 주기
```

| 참고 문서 | 정하는 것 |
|---|---|
| [logbook.md](skills/make-it-fail/references/logbook.md) | 빠른 살펴보기, 문제 진술, 로그북 여섯 항목, 꼬리표, 관문 표, 진단 노트 |
| [loop.md](skills/make-it-fail/references/loop.md) | 루프의 네 조건, 루프를 만드는 열 가지 방법, 고정할 입력, 간헐 버그, 사람이 돌리는 루프, 비밀 값 가리기 |
| [minimise.md](skills/make-it-fail/references/minimise.md) | 뺄 것, 절반씩 빼기, 일찍 멈추기, 차이 줄이기, 이분 탐색 |
| [hypotheses.md](skills/make-it-fail/references/hypotheses.md) | 과학적 방법, 가설의 재료, 경계에서 확인하기, 성능 저하, 다시 시도하기 전 후보 둘 |
| [fix.md](skills/make-it-fail/references/fix.md) | 맞는 테스트 자리, 빨강·초록·빨강·초록, "저절로 사라진" 버그, 원인 고치기, 닫기 |
| [sources.md](skills/make-it-fail/references/sources.md) | 실제로 생긴 일에서 나온 규칙, 미리 정한 규칙, 읽은 절 |

스킬의 한국어 전문은 [SKILL.ko.md](skills/make-it-fail/SKILL.ko.md)와 [sources.ko.md](skills/make-it-fail/references/sources.ko.md)에 있습니다. 에이전트는 영어 `SKILL.md`만 읽습니다. 사람만 일으킬 수 있는 버그에는 [human-loop.template.sh](skills/make-it-fail/scripts/human-loop.template.sh)를 씁니다. 번호 붙은 단계로 안내하고, 답을 시각과 함께 `KEY=VALUE`로 찍습니다.

## 설치

Claude Code:

```
/plugin marketplace add robfold/make-it-fail
/plugin install make-it-fail@make-it-fail
```

다른 에이전트는 [skills CLI](https://skills.sh)로 설치합니다.

```
npx skills add robfold/make-it-fail
```

또는 [`skills/make-it-fail/`](skills/make-it-fail/) 폴더를 에이전트의 스킬 폴더에 복사합니다. Claude Code는 `~/.claude/skills/`입니다.

## 사용

에이전트에게 "디버깅해", "왜 깨졌어?", "느려졌어"처럼 말하면 됩니다. 직접 부를 수도 있습니다.

```text
$make-it-fail 행이 500개 넘는 계정에서 CSV 내보내기가 빈 파일을 돌려줍니다. 지난주에는 됐습니다. 원인을 말하기 전에 이 증상에서 빨개지는 루프부터 만드세요.
```

스킬이 하는 일은 이렇습니다.

1. 10분 동안 빠르게 살펴본 뒤 문제 진술로 로그북을 엽니다.
2. 이 버그에서 빨개지는 명령 하나를 만들고, 알려진 상태에서 실패를 일으킵니다.
3. 남은 요소가 모두 꼭 필요해질 때까지 사례를 줄입니다.
4. 예측이 붙은 가설에 순위를 매겨 보여 드립니다.
5. 실험 하나로 예측 하나를 시험합니다.
6. 맞는 테스트 자리에 실패하는 회귀 테스트를 쓰고 고칩니다. 수정을 뺐다가 다시 넣어 증명합니다.
7. 커밋이나 PR에 진단 노트를 쓰고, 줄마다 꼬리표를 달아 읽어 드립니다.

루프를 만들 수 없으면 멈춥니다. 시도한 것을 적고, 접근 권한이나 가린 자료나 계측 허락을 요청합니다.

## 시험

```sh
python3 -m unittest discover -s tests
```

## 출처

규칙은 에이전트 스킬을 공개하고 설치하며 정했습니다. 그 과정에서 명령 몇 개가 실패했고, 실패 원인은 오류 문구가 처음 가리킨 것과 달랐습니다. 그리고 다음 세 권과 대조했습니다.

- Andreas Zeller, *Why Programs Fail*
- David J. Agans, *Debugging*
- Diomidis Spinellis, *Effective Debugging*

이 스킬은 Matt Pocock의 [`mattpocock/skills`](https://github.com/mattpocock/skills)(MIT)에 있는 [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs)를 다시 설계했습니다. 글은 모두 새로 썼습니다. 실제로 읽은 절, 실제로 생긴 일에서 나온 규칙, 미리 정한 규칙은 [sources.md](skills/make-it-fail/references/sources.md)에 적었습니다.

## 라이선스

[MIT](LICENSE)
