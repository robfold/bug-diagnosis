# 출처 (한국어)

영어 정본은 [sources.md](sources.md)다. 이 파일은 같은 내용을 사람이 읽도록 옮긴 것이다.

## 실제로 생긴 일

규칙은 한 작업 세션에서 정했다. 그 세션은 에이전트 스킬 묶음을 공개하고 설치했다. 그 과정에서 명령 몇 개가 실패했다. 실패 원인은 오류 문구가 처음 가리킨 것과 달랐다.

다음 규칙은 실제로 생긴 일에서 나왔다.

| 규칙 | 생긴 일 |
|---|---|
| 다시 시도하기 전에 후보 둘 ([hypotheses.md](hypotheses.md)) | `git add $files`가 `pathspec did not match`로 실패했다. 첫 해석은 파일을 가리켰다. 원인은 셸이었다. 셸이 변수를 단어로 나누지 않았다. 명령 하나로 두 후보를 갈랐다. |
| 다시 시도하기 전에 후보 둘 | 커밋 작성자가 모두 맞는데도 push가 `Author profile mismatch`로 거절됐다. 원인은 커밋이 아니었다. pre-push 훅이 읽는 저장소 단위 작성자 설정이 빠져 있었다. |
| 다시 시도하기 전에 후보 둘 | 설치가 `EXTERNAL SKILL CHANGED`로 멈췄다. 원인은 변조가 아니었다. 같은 세션이 앞서 그 스킬에 머지한 변경이었다. |
| 성공 한 줄은 실행이 아니다 ([logbook.md](logbook.md)) | 설치 도구가 `Installed 9 skills`를 찍었다. 실제로는 프로필 폴더 하나에만 복사해서 다른 에이전트가 못 봤다. 런타임 폴더를 하나씩 확인하고서야 빈자리가 보였다. |

나머지 규칙은 미리 정했다. 이유는 다음과 같다.

| 규칙 | 이유 |
|---|---|
| 명령 없이는 이론도 없다 | 빨개지는 루프가 없으면 이론을 시험할 대상이 없다. 코드를 읽기만 하면 추측이 나온다. |
| 빨강 뒤 초록이 없는 수정은 끝난 것이 아니다 | 같은 검사가 먼저 이 버그에서 빨갰어야 초록 실행이 증거가 된다. |
| 실험 하나에 변경 하나 | 한 실행에서 두 가지를 바꾸면 어느 쪽이 효과를 냈는지 말할 수 없다. |
| 너무 얕은 테스트 자리는 그 자체로 발견이다 | 실제 호출 방식을 재현하지 못하는 테스트는 버그가 남아 있어도 통과한다. |
| 비밀 값은 밖으로 내지 않는다 | 명령, 출력, 수집 자료에는 토큰과 인증 헤더가 자주 들어 있다. 에이전트는 그것을 사용자에게 보여 준다. |
| 진단과 수정은 로컬에서 한다 | 진단에는 외부 쓰기가 필요 없다. 외부 쓰기에는 따로 승인 절차가 있다. |

## 읽은 자료

아래 절은 이 스킬을 만들며 O'Reilly Learning에서 읽었다. 세 책은 사람이 소프트웨어와 하드웨어를 디버깅하는 법을 다룬다. 이것을 코딩 에이전트에 적용한 것은 이 스킬의 해석이다. 저자들이 그렇게 주장하지는 않았다.

| 자료 | 읽은 절 | 이 스킬에서 쓰인 곳 |
|---|---|---|
| Andreas Zeller, *Why Programs Fail*, 2nd ed. (Morgan Kaufmann, 2009) | 4장 Reproducing Problems: 4.1, 4.3(4.3.4 시간, 4.3.5 난수, 4.3.9 디버깅 도구의 영향), 4.5.1 Setting Up a Control Layer, 4.7 Concepts. 5장 Simplifying Problems: 5.1, 5.3 Manual Simplification, 5.8.2 Stop Early, 5.8.3 Syntactic Simplification, 5.8.4 Isolate Differences, Not Circumstances, 5.9 Concepts. 6장 Scientific Debugging: 6.2, 6.4 Explicit Debugging, 6.5 Keeping a Logbook, 6.6 Debugging Quick-and-Dirty, 6.8 Deriving a Hypothesis. | 실패는 두 번 필요하다. 관찰할 때 한 번, 수정을 확인할 때 한 번이다([loop.md](loop.md)). 고정할 입력 표와 단위 경계의 제어 층이 여기서 왔다(3단계, [loop.md](loop.md)). 관찰이 버그를 바꾸는 현상도 다룬다([loop.md](loop.md)). 꼭 필요한 조건 가리기, 절반씩 빼기, 구조 단위로 빼기, 일찍 멈추기, 차이 줄이기(4단계, [minimise.md](minimise.md)). 가설 반복과 "새 가설은 앞선 관찰을 모두 설명한다"는 규칙(5단계, [hypotheses.md](hypotheses.md)). 로그북의 여섯 항목과 빠른 살펴보기 10분 제한(1단계, [logbook.md](logbook.md)). |
| David J. Agans, *Debugging* (AMACOM, 2002) | 2장 The Rules. 4장 Make It Fail: Do It Again, Start at the Beginning, Stimulate the Failure, Don't Simulate the Failure, What If It's Intermittent?, A Hard Look at Bad Luck, Lies, Damn Lies, and Statistics, Did You Fix It, or Did You Get Lucky?, Never Throw Away a Debugging Tool. 11장 If You Didn't Fix It, It Ain't Fixed: Check That It's Really Fixed, Check That It's Really Your Fix That Fixed It, It Never Just Goes Away by Itself, Fix the Cause, Fix the Process. | 알려진 상태에서 시작하기와 흉내 대신 자극하기가 여기서 왔다. 간헐 버그는 실행마다 기록해 특징을 찾는다(3단계, [loop.md](loop.md)). 2장 목록의 Change One Thing at a Time과 Quit Thinking and Look(6단계, [hypotheses.md](hypotheses.md)). 수정을 뺐다가 다시 넣기(7단계, [fix.md](fix.md)). 원인 없이 멈춘 버그는 아직 열려 있다. 멈춰야 하면 덫을 남기고, 원인을 고치고, 절차의 빈틈을 적는다([fix.md](fix.md)). 다시 쓸 실행 틀은 남긴다([fix.md](fix.md)). |
| Diomidis Spinellis, *Effective Debugging* (Addison-Wesley, 2016) | 1장 High-Level Strategies: Item 1, Item 3 Confirm That Preconditions and Postconditions Are Satisfied, Item 4 Drill Up from the Problem to the Bug or Down from the Program's Start to the Bug, Item 5 Find the Difference between a Known Good System and a Failing One. | 짧고 자족적인 예시가 붙은 문제 진술(1단계, [logbook.md](logbook.md)). 들어갈 때 입력과 나올 때 결과를 본다. 충돌, 멈춤, 오류 문구에서는 위로 거슬러 오르고, 느림과 불안정한 서비스에서는 위에서 아래로 내려간다(6단계, [hypotheses.md](hypotheses.md)). 정상 시스템과 실패 시스템의 차이를 모두 비교한다. 로그 비교 전에 잡음을 걷고, 변경을 이분 탐색한다(4단계, [minimise.md](minimise.md)). |

## 원본

Matt Pocock의 [`mattpocock/skills`](https://github.com/mattpocock/skills)(MIT, `bbadaa6`)에 있는 [`diagnosing-bugs`](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs)를 다시 설계했다.

- 이어받은 것: 루프 먼저, 단계 순서, 순위를 매긴 반증 가능 가설, 접두어를 붙인 디버그 로그, 맞는 테스트 자리 규칙, 사람에게 재현 절차를 안내하는 스크립트다.
- 바꾼 것: 단계마다 관문을 두었다. 확인됨·추론·미확인 꼬리표가 붙은 로그북, 10분 빠른 살펴보기, 입력 고정 표를 더했다. 빨강·초록·빨강·초록 증명, 다시 시도하기 전 후보 둘, 진단 노트도 새로 넣었다. 문장과 스크립트는 새로 썼다.

## 함께 쓰는 스킬

- [solo-agent-guards](https://github.com/robfold/solo-agent-guards): 테스트가 주장하는 것을 실제로 잡는지 증명하고 "완료" 보고를 정직하게 지킨다.
- [seam-sense](https://github.com/robfold/seam-sense): 맞는 테스트 자리가 없어 모듈의 인터페이스를 다시 짜야 할 때 쓴다.
- [show-the-proof](https://github.com/robfold/show-the-proof): 진단 노트를 담을 PR 본문을 쓴다.
