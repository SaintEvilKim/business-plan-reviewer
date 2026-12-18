"""설치 마법사. 스킬 폴더를 Claude Code 개인 스킬 폴더(~/.claude/skills/)로 복사한다.

사용: python install.py              (저장소 맨 위 폴더에서, 질문에 답하며 설치)
      python install.py --print-target   (설치할 위치만 출력하고 끝)

순서: 1) 컴퓨터 환경 확인  2) 설치 질문  3) 동의 후 복사  4) 설치 영수증 만들기  5) 설치한 스킬 확인
- 표준 라이브러리만 쓴다. 인터넷에 접속하지 않는다. 설치 위치 밖에는 쓰지 않는다.
- 동의하지 않으면 아무것도 쓰지 않고 끝난다(종료코드 1).
종료코드: 0 설치와 확인 통과, 1 취소 또는 확인 실패, 2 환경 문제.
"""
import datetime
import hashlib
import json
import platform
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL_NAME = "business-plan-reviewer"
SOURCE = ROOT / "skills" / SKILL_NAME
RECEIPT = "설치영수증.json"
LINK = re.compile(r"\]\((references/[^)#]+)\)")


def target_dir():
    return Path.home() / ".claude" / "skills" / SKILL_NAME


def ask(question, default=False):
    """예/아니오 질문. 빈 답은 기본값."""
    hint = "[예/아니오, Enter만 누르면 %s]" % ("예" if default else "아니오")
    try:
        answer = input("%s %s: " % (question, hint)).strip().lower()
    except EOFError:
        answer = ""
    if not answer:
        return default
    return answer in {"예", "네", "y", "yes", "ㅇ"}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_env():
    """환경 확인. (문제 목록, 정보) 를 돌려준다."""
    problems = []
    if sys.version_info < (3, 8):
        problems.append("파이썬 3.8 이상이 필요합니다. 지금 버전은 %s입니다." % platform.python_version())
    if not (SOURCE / "SKILL.md").is_file():
        problems.append("스킬 폴더를 찾지 못했습니다. 저장소를 통째로 내려받았는지 확인하십시오: %s" % SOURCE)
    info = {
        "python": platform.python_version(),
        "os": platform.platform(),
        "claude_cli": bool(shutil.which("claude")),
    }
    return problems, info


def frontmatter_name(skill_md):
    text = skill_md.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return None
    head = text[4:text.find("\n---\n", 4)]
    for line in head.split("\n"):
        if line.startswith("name:"):
            return line[5:].strip()
    return None


def prove(target):
    """설치된 스킬의 이름과 SKILL.md가 가리키는 references 파일이 모두 있는지 확인한다."""
    skill_md = target / "SKILL.md"
    name = frontmatter_name(skill_md)
    links = sorted(set(LINK.findall(skill_md.read_text(encoding="utf-8"))))
    missing = [l for l in links if not (target / l).is_file()]
    return [
        {"check": "frontmatter name", "expected": SKILL_NAME, "found": name, "ok": name == SKILL_NAME},
        {"check": "references 링크", "count": len(links), "missing": missing, "ok": bool(links) and not missing},
    ]


def main(argv):
    sys.stdout.reconfigure(encoding="utf-8")
    target = target_dir()
    if "--print-target" in argv:
        print(target)
        return 0

    print("1) 컴퓨터 환경 확인")
    problems, info = check_env()
    print("   파이썬 %s, Claude Code 명령 %s" % (info["python"], "있음" if info["claude_cli"] else "못 찾음"))
    if problems:
        for p in problems:
            print("   설치할 수 없습니다: " + p)
        return 2

    print("2) 설치 질문")
    print("   설치 위치: %s" % target)
    if not ask("위 설치 위치에 스킬을 설치할까요?"):
        print("설치하지 않았습니다. 아무 파일도 바꾸지 않았습니다.")
        return 1
    if target.exists() and not ask("같은 이름의 폴더가 이미 있습니다. 안의 파일을 모두 지우고 새로 설치할까요?"):
        print("설치하지 않았습니다. 기존 폴더는 그대로입니다.")
        return 1

    print("3) 파일 복사")
    if target.exists():
        shutil.rmtree(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", RECEIPT))
    files = sorted(p for p in target.rglob("*") if p.is_file())
    print("   파일 %d개를 복사했습니다." % len(files))

    print("4) 설치 영수증 만들기")
    receipt = {
        "skill": SKILL_NAME,
        "installed_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "source": str(SOURCE),
        "target": str(target),
        "environment": info,
        "files": {p.relative_to(target).as_posix(): sha256(p) for p in files},
    }

    print("5) 설치한 스킬 확인")
    proof = prove(target)
    receipt["proof"] = proof
    (target / RECEIPT).write_text(json.dumps(receipt, ensure_ascii=False, indent=1), encoding="utf-8")
    for r in proof:
        print("   %s %s" % ("통과" if r["ok"] else "실패", r["check"]))
    print("   설치 영수증: %s" % (target / RECEIPT))
    if not all(r["ok"] for r in proof):
        print("설치한 스킬 확인에 실패했습니다. 설치 영수증의 proof 부분에 실패한 검사가 적혀 있습니다.")
        return 1
    print("설치를 마쳤습니다. Claude Code를 다시 시작한 뒤 「이 사업계획서 심사위원처럼 검토해줘」처럼 말해 시작하십시오.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
