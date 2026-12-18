"""계약 검사. 모델을 부르지 않는다. 표준 라이브러리만 쓴다.

실행: python -m unittest discover -s tests -v   (저장소 맨 위 폴더에서)
"""
import re
import subprocess
import sys
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "business-plan-reviewer"
SKILL = ROOT / "skills" / NAME
REFS = SKILL / "references"
EXAMPLES = ROOT / "examples"
UPSTREAM = "https://github.com/203050company/kstartup-business-plan-reviewer"
COMPANION = "https://github.com/SaintEvilKim/oh-my-jiwon"

# 공개 저장소에 들어가면 안 되는 일반 유출 패턴: 로컬 드라이브 경로, 내부 지침 파일 이름, 내부 관측 번호.
LEAK = re.compile(r"(?<![A-Za-z])[A-Z]:[\\/]|CLAUDE\.md|관측 ?\d{4}")
# 유지보수자만 가진 추가 금지어 목록(저장소에 넣지 않는 파일, 한 줄 정규식). 없으면 그 시험은 건너뛴다.
PRIVATE_LIST = ROOT / "tmp" / "forbidden_local.txt"
# README에 쓰면 안 되는 결과 약속 표현.
PROMISE = re.compile(r"합격|보장|통과율")
MD_LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
EXPECTED_REFS = {
    "evidence-sourcing-checklist.md", "extraction-defect-gate.md", "machine-checks.md", "qa-generation.md",
    "research-gap-guide.md", "review-output-format.md", "reviewer-environment.md", "risk-patterns.md",
    "submission-package-check.md",
}


def frontmatter(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise ValueError("frontmatter 없음: %s" % path)
    head = text[4:text.index("\n---\n", 4)]
    fields = {}
    for line in head.split("\n"):
        if line and not line.startswith(" ") and ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def tracked_files():
    """커밋 대상 파일. git 저장소면 git ls-files, 아니면 tmp·dist·.git을 뺀 전체."""
    if (ROOT / ".git").exists():
        out = subprocess.run(["git", "-c", "core.quotepath=off", "ls-files", "-z"], cwd=str(ROOT),
                             capture_output=True, check=True).stdout.decode("utf-8")
        return [ROOT / p for p in out.split("\0") if p]
    skip = {"tmp", "dist", ".git", "__pycache__"}
    return [p for p in ROOT.rglob("*") if p.is_file() and not (set(p.relative_to(ROOT).parts) & skip)]


def hits(pattern, files):
    found = []
    for f in files:
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for n, line in enumerate(text.splitlines(), 1):
            if pattern.search(line):
                found.append("%s:%d" % (f.relative_to(ROOT).as_posix(), n))
    return found


class Skill(unittest.TestCase):
    def test_frontmatter_name_matches_folder(self):
        fields = frontmatter(SKILL / "SKILL.md")
        self.assertEqual(fields.get("name"), NAME)
        self.assertEqual(SKILL.name, fields.get("name"))
        self.assertTrue(fields.get("description"))

    def test_reference_files(self):
        self.assertEqual({p.name for p in REFS.glob("*.md")}, EXPECTED_REFS)

    def test_links_exist_and_stay_inside(self):
        checked = 0
        for md in [SKILL / "SKILL.md", *sorted(REFS.glob("*.md"))]:
            for target in MD_LINK.findall(md.read_text(encoding="utf-8")):
                if target.startswith(("http://", "https://")):
                    continue
                resolved = (md.parent / target).resolve()
                self.assertTrue(resolved.exists(), "%s -> %s" % (md.name, target))
                self.assertIn(SKILL.resolve(), [resolved, *resolved.parents], "%s -> %s" % (md.name, target))
                checked += 1
        # 분모: SKILL.md만 해도 references 링크가 9개 넘게 있다.
        self.assertGreaterEqual(checked, 9)

    def test_every_reference_is_linked_from_skill(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        for name in EXPECTED_REFS:
            self.assertIn("references/" + name, text, name)

    def test_section_sign_only_for_notice_clauses(self):
        # 남는 「§」는 공고문 조항 표기(「공고 §」)뿐이어야 한다.
        for f in [SKILL / "SKILL.md", *REFS.glob("*.md")]:
            for line in f.read_text(encoding="utf-8").splitlines():
                for m in re.finditer("§", line):
                    self.assertEqual(line[max(0, m.start() - 3):m.start()], "공고 ", "%s: %s" % (f.name, line))


class Leak(unittest.TestCase):
    def test_detector_catches_a_planted_leak(self):
        # 음성 시험: 검사기가 실제로 잡는지 먼저 본다.
        planted = ROOT / "tmp" / "leak_probe.md"
        planted.parent.mkdir(exist_ok=True)
        planted.write_text("정상 문장\n내부 경로 " + "C" + ":" + "/Users/someone/a.md\n", encoding="utf-8")
        self.assertEqual(hits(LEAK, [planted]), ["tmp/leak_probe.md:2"])

    def test_no_generic_leak_in_tracked_files(self):
        files = tracked_files()
        self.assertGreater(len(files), 10)
        self.assertEqual(hits(LEAK, files), [])

    def test_no_private_forbidden_words_in_tracked_files(self):
        if not PRIVATE_LIST.is_file():
            self.skipTest("유지보수자 전용 금지어 목록이 없습니다: tmp/forbidden_local.txt")
        pattern = re.compile(PRIVATE_LIST.read_text(encoding="utf-8").strip())
        probe = ROOT / "tmp" / "private_probe.md"
        first_word = pattern.pattern.split("|")[0]
        probe.write_text("문장 %s 문장\n" % first_word, encoding="utf-8")
        self.assertEqual(hits(pattern, [probe]), ["tmp/private_probe.md:1"])
        self.assertEqual(hits(pattern, tracked_files()), [])


class Docs(unittest.TestCase):
    def test_readme(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn(UPSTREAM, text)
        self.assertIn(COMPANION, text)
        self.assertIn("python install.py", text)
        self.assertIn("examples/03_검토결과.md", text)
        self.assertEqual(PROMISE.findall(text), [])

    def test_notices(self):
        text = (ROOT / "THIRD_PARTY_NOTICES.md").read_text(encoding="utf-8")
        self.assertIn(UPSTREAM, text)
        self.assertIn("Copyright (c) 2026 203050company", text)
        self.assertTrue((ROOT / "LICENSE").read_text(encoding="utf-8").startswith("MIT License"))

    def test_examples_are_marked_fictional(self):
        for name in ["01_가상_신청서.md", "02_가상_공고_평가항목.md", "03_검토결과.md"]:
            self.assertTrue((EXAMPLES / name).read_text(encoding="utf-8").startswith("가상 예시"), name)


class Zip(unittest.TestCase):
    def test_build_zip(self):
        p = subprocess.run([sys.executable, "-B", str(ROOT / "tools" / "build_zip.py")], capture_output=True,
                           encoding="utf-8", cwd=str(ROOT))
        self.assertEqual(p.returncode, 0, p.stderr)
        names = zipfile.ZipFile(ROOT / "dist" / (NAME + ".zip")).namelist()
        self.assertIn(NAME + "/SKILL.md", names)
        self.assertEqual(len(names), 1 + len(EXPECTED_REFS))


if __name__ == "__main__":
    unittest.main()
