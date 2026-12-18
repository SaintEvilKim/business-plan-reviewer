# business-plan-reviewer 🔎

### 사업계획서, 내기 전에 심사위원 눈으로.

> 「이 사업계획서 심사위원처럼 검토해줘」
>
> 이 한 줄이면 됩니다.

다 써 놓은 정부 지원사업 사업계획서를 **내기 전에** 심사위원 자리에서 한 번 더 읽어 주는 Claude 스킬입니다.
공고 평가항목과 문항을 하나씩 맞대어 보고, 사실과 계획이 섞인 문장, 출처 없는 숫자, 서로 다른 숫자, 심사위원이 걸고넘어질 표현을 찾아 **복사해서 바로 고칠 수 있는 수정안**까지 돌려 드립니다.

그리고 이 스킬의 진짜 무기는 따로 있습니다.

**🚫 근거 없는 판단을 하지 않습니다.** 배점표를 주지 않았는데 「82점」을 매기거나, 확률·등급을 지어내지 않습니다. 직접 확인하지 못한 것은 「확인 불가」라고 적고, 무엇을 열어 보고 무엇을 못 열어 봤는지까지 밝힙니다.

---

## 🤔 혹시 이런 상태인가요?

- 마감은 내일인데, 내 사업계획서가 평가항목에 다 답했는지 확신이 없다.
- 「시장 규모 4조 원」이라고 썼는데, 출처를 어디 적었는지 기억이 안 난다.
- 3쪽에는 5,000만 원, 7쪽에는 4,500만 원. 이런 게 더 숨어 있을 것 같다.
- 「경쟁사가 없습니다」라고 써도 되는지 찜찜하다.
- 발표평가에서 무슨 질문이 나올지 감이 안 온다.

그렇다면 제출 버튼을 누르기 전에 한 번 돌려 보세요.

## ✨ 무엇이 다른가

### 1. 📋 공고 평가항목과 문항을 하나하나 맞대기
공고문과 신청양식을 주면 문항마다 「답했는가, 순서·분량을 지켰는가」를 표로 보여 드립니다. 문항 대조는 번호가 아니라 **문항 제목 문자열**로 겁니다. 빠진 문항, 두 번 나온 문항이 그대로 드러납니다.

### 2. 🎯 배점표가 없으면 점수를 만들지 않습니다
공식 배점표를 줬을 때만 그 배점을 씁니다. 없으면 `충족 / 보완 필요 / 중대 결함 / 확인 불가` 네 가지로만 판정합니다. 30/30/20/20 같은 고정 배점, 확률, 「AI 의심도」 같은 숫자는 어떤 경우에도 만들지 않습니다.

### 3. 🧾 사실·계획·추정·미확인을 가려냅니다
「재구독률 90%를 달성했습니다」가 실적인지 목표인지, 「협약 완료」가 확인된 사실인지. 문장마다 네 단계로 나눠 보고, 계획을 실적처럼 쓴 문장을 짚어 고칠 방향을 드립니다.

### 4. 🔢 숫자·출처를 본문에서 직접 뽑아 봅니다
작성자가 적어 둔 「확인 필요」 목록만 믿지 않습니다. 수치, 퍼센트, 조문·별표 번호, 날짜를 본문에서 직접 뽑아 출처·기준연도·범위·단위가 함께 있는지 보고, 같은 대상이 문서 곳곳에서 다르게 적힌 곳을 대조표로 보여 드립니다.

### 5. ⚠️ 심사위원이 걸고넘어지는 위험 패턴
경쟁사 부재 주장, 「시장의 1%만 차지해도」 논리, 수익모델 부재, 외주 의존, 성능 과장, 칸 주제 이탈. 위험·주의·권고 세 등급으로만 표시하고, 근거 없는 감점률은 붙이지 않습니다.

### 6. 🎤 발표평가 예상 질문과 방어 메모
기술·사업·공공·재무 관점의 예상 질문과, 질문마다 무엇으로 답할지 방향을 만들어 드립니다. 문서의 약한 고리가 곧 질문이 됩니다.

### 7. 📦 제출서류 묶음까지 봅니다
첨부(IR 덱, 사업자등록증, 재무제표 등)나 다단계 신청 화면이 함께 있으면, 본문과 첨부의 고객 정의·핵심 수치가 서로 맞는지, 서류 번호마다 파일이 하나씩인지, 증명서 발급 유형이 공고가 받는 것인지 확인합니다.

### 8. ✂️ 복붙 가능한 수정안과 우선순위
지적만 하고 끝나지 않습니다. 수정 우선순위는 이 원고에서 실제로 센 것(중대 결함 수, 문항별 미충족, 공고가 밝힌 배점)으로 정하고, 바로 붙여 넣을 수 있는 수정 문장을 드립니다. 사실을 바로잡는 수정과, 우리 입장을 약하게 만드는 양보 문구는 나눠서 양보는 사용자 결정으로 따로 올립니다.

### 9. 🙈 무엇을 못 봤는지도 적습니다
검토 끝에 **검사 모수**(문항 몇 개, 수치 주장 몇 건을 봤는지), **지적 건수**, 그리고 **지적 직전까지 갔다가 넘긴 것과 그 이유**를 반드시 적습니다. 「지적 3건」이 꼼꼼해서인지 덜 봐서인지 판단할 수 있게요.

## 🆚 oh-my-jiwon과 무엇이 다른가요?

같은 제작자의 [oh-my-jiwon](https://github.com/SaintEvilKim/oh-my-jiwon)은 **처음 쓰는 분**을 위한 스킬입니다. 질문에 답해 사실 장부를 만들고, 그 장부로 칸별 문안을 쓰고, 「떨어졌다면 왜일까」 검수를 합니다. 그 검수는 사실 장부와 대조하므로 장부가 있어야 돕니다.

business-plan-reviewer는 **이미 쓴 초안을 검토**하는 스킬입니다.

| | oh-my-jiwon | business-plan-reviewer |
|---|---|---|
| 시작점 | 빈 화면, 질문 24개 | 이미 쓴 사업계획서 초안 |
| 필요한 것 | 내 답(사실 장부) | 초안 하나면 시작. 공고문·평가항목·배점표가 있으면 더 정확 |
| 하는 일 | 장부 → 자격 점검 → 칸별 문안 → 탈락 가정 검수 | 평가항목 대조, 정합성, 사실·수치·출처, 위험 패턴, 예상 질문, 제출서류 묶음 점검, 수정안 |

처음부터 쓴다면 oh-my-jiwon, 다 썼으면 business-plan-reviewer. 함께 써도 됩니다.

## 👀 예시

실제 회사·인물·공고와 관계없는 **가상 사업**(동네 반찬 정기배송)으로 돌려 본 결과입니다. 이 스킬을 실제로 한 번 실행해 나온 출력을 그대로 담았습니다.

- 검토한 초안: [examples/01_가상_신청서.md](examples/01_가상_신청서.md) (일부러 고칠 점을 남긴 초안)
- 가상 공고 평가항목: [examples/02_가상_공고_평가항목.md](examples/02_가상_공고_평가항목.md)
- 검토 결과: [examples/03_검토결과.md](examples/03_검토결과.md)

## 🚀 설치

### Claude Code

파이썬 3.8 이상이 필요합니다. 저장소 맨 위 폴더에서 아래 명령을 실행하고, 질문에 「예」로 답합니다.

```
python install.py
```

스킬 폴더가 `~/.claude/skills/business-plan-reviewer/`로 복사되고, 그 폴더에 설치 영수증(`설치영수증.json`)이 남습니다. 설치가 끝나면 Claude Code를 다시 시작하고 「이 사업계획서 심사위원처럼 검토해줘」처럼 말하면 됩니다.

### Claude Code 플러그인으로 설치

저장소를 내려받지 않고 Claude Code 안에서 아래 두 줄로도 설치할 수 있습니다.

```
/plugin marketplace add SaintEvilKim/claude-skills
/plugin install business-plan-reviewer@saintevilkim-skills
```

플러그인으로 설치하면 설치 질문과 설치 영수증이 없습니다. 위 `python install.py`로 이미 설치했다면 둘 중 하나만 쓰십시오. 같은 스킬 묶음 안내는 [claude-skills](https://github.com/SaintEvilKim/claude-skills)에 있습니다.

### claude.ai

아래 명령으로 `dist/`에 업로드용 zip을 만들어 스킬로 올립니다.

```
python tools/build_zip.py
```

## 🙋 자주 묻는 질문

**Q. 이 검토를 받으면 선정되나요?**
A. 이 스킬은 선정 여부를 약속하지 않습니다. 하는 일은 심사위원이 짚을 만한 곳을 제출 전에 먼저 찾아 보여 드리는 것입니다. 최종 판단과 신청서의 책임은 신청자 본인에게 있습니다.

**Q. 공고문이나 배점표가 없어도 되나요?**
A. 됩니다. 다만 배점표가 없으면 점수 대신 네 가지 상태로만 판정하고, 공고문을 주지 않았으면 자격요건은 「미검토」로 맨 앞에 적습니다. 주는 자료가 많을수록 검토가 구체적이 됩니다.

**Q. 제 사업 정보가 어딘가로 나가나요?**
A. 이 스킬은 Claude가 읽는 지침과 참고 문서 묶음이라, 스킬 자체에는 따로 서버나 외부 전송 코드가 없습니다. 검토할 초안은 평소 Claude에게 문서를 보여 줄 때와 같은 경로로 처리됩니다. 설치 스크립트는 인터넷에 접속하지 않습니다.

## 🙏 원작 표기

위험 패턴과 검토 환경 원칙은 [kstartup-business-plan-reviewer](https://github.com/203050company/kstartup-business-plan-reviewer)(MIT)의 개념을 참고했고, 근거 없는 감점률과 출처 없는 수치는 빼고 새로 썼습니다. 자세한 고지는 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)에 있습니다.

## 🧪 계약 검사 (개발자용)

```
python -m unittest discover -s tests -v
```

## 📄 라이선스

MIT

## English

A Korean-language Claude skill that reviews a drafted Korean government grant business plan from a reviewer's point of view. It checks the plan against the call's evaluation criteria and form questions, and does not assign scores when the call publishes no scoring table.

- Question-by-question check against the application form, matched by question title
- Separates facts, plans, estimates, and unverified claims; flags numbers without a source, base year, range, or unit
- Flags common risk patterns and lists likely questions for the presentation round
- Paste-ready revision text, prioritized by what was actually counted in the draft
- Ends by stating how much was checked, how many issues were found, and what was not checked

Install as a Claude Code plugin (`/plugin marketplace add SaintEvilKim/claude-skills`, then `/plugin install business-plan-reviewer@saintevilkim-skills`), with `python install.py` for Claude Code, or build a zip for claude.ai with `python tools/build_zip.py`.

The skill instructions and outputs are in Korean. MIT licensed.

---

**English summary.** A Claude skill that reviews a finished Korean government grant business plan from a judge's point of view before you submit it: checks every question against the official evaluation items, flags facts mixed with plans, unsourced or inconsistent numbers, risky claims, and the submission package, and drafts likely presentation questions and copy-ready fixes. It never invents scores, probabilities, or grades without an official scoring table. For writing a plan from scratch, see [oh-my-jiwon](https://github.com/SaintEvilKim/oh-my-jiwon).
