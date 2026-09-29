"""Rebuild candidate reading copies; never edit the pinned CR07 sources.

This is a transport repair, not a mathematical proof checker. Every text change
is emitted in a literal-safe diff; repairs.json pins source and output hashes.
Run with Python 3.12 from any directory. No third-party dependencies.
"""

import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROUND = HERE.parent
EXPECTED = {
    "RABT6": "be97397ceed27ba5eedbf35772aaef555a428dea97e6b6f6768f8ecad30e68de",
    "COBR5": "bf59b95a9bbcb828648e78c126b903006e048be71285860116afb37431d2788f",
    "FALC6": "285b320a6e30de3a35c84409abac3178e6a04f13c095efef1d7577893a303327",
}
COMMANDS = set(
    """
Delta Gamma Lambda Longrightarrow Omega Psi alpha ast begin beta binom boxed cap cdot
cdots delta displaystyle ell end epsilon equiv eta frac gamma gcd ge geq iff in
infty kappa lambda lceil ldots le left leftrightarrow leq lfloor liminf limsup
log longrightarrow lor mapsto mathbb mathbf mathcal mathfrak mathscr max mid min
mu ne neq nmid notin nu operatorname phi pi pmod prod qquad quad rceil rfloor
right setminus sqrt substack subseteq sum theta to triangle varepsilon
""".split()
)
ORDERED = sorted(COMMANDS, key=lambda x: (-len(x), x))


def restore_word(word: str) -> str:
    """Restore macro spellings inside math, including concatenated variables."""
    result = []
    pos = 0
    while pos < len(word):
        match = next((c for c in ORDERED if word.startswith(c, pos)), None)
        if match:
            result.append("\\" + match)
            pos += len(match)
            if pos < len(word) and word[pos].isalpha():
                result.append(" ")
        else:
            result.append(word[pos])
            pos += 1
    return "".join(result)


def restore_math(value: str) -> str:
    # Text/operator names and existing TeX control words are literal islands.
    protected = []

    def hold(match: re.Match) -> str:
        protected.append(match.group())
        return f"§{len(protected) - 1}§"

    value = re.sub(r"\\(?:text|operatorname|begin|end|tag)\{[^{}]*\}", hold, value)
    value = re.sub(r"\\rm\s+[A-Za-z]+", hold, value)
    # A restored control byte may abut another stripped command: e.g. trianglemathcal.
    value = re.sub(
        r"\\([A-Za-z]+)",
        lambda m: (
            hold(m) if m[1] not in COMMANDS and not any(m[1].startswith(c) for c in ORDERED) else restore_word(m[1])
        ),
        value,
    )
    value = re.sub(r"\\[A-Za-z]+", hold, value)
    value = re.sub(r"[A-Za-z]{2,}", lambda m: restore_word(m[0]), value)
    for i, item in enumerate(protected):
        value = value.replace(f"§{i}§", item)
    value = value.replace(r"\left{", r"\left\{").replace(r"\right}", r"\right\}")
    return value


def restore_inline(line: str) -> str:
    """Use outer balanced parentheses, so nested math stays in one span."""
    result = []
    pos = 0
    while pos < len(line):
        if line[pos] == "`":
            end = line.find("`", pos + 1)
            end = len(line) - 1 if end < 0 else end
            result.append(line[pos : end + 1])
            pos = end + 1
            continue
        if line[pos] != "(":
            result.append(line[pos])
            pos += 1
            continue
        depth, end = 1, pos + 1
        while end < len(line) and depth:
            depth += (line[end] == "(") - (line[end] == ")")
            end += 1
        whole = line[pos:end]
        content = whole[1:-1]
        math = (
            re.search(r"[_^=<>\\]", content)
            or (" " not in content and any(c in content for c in COMMANDS))
            or re.fullmatch(r"[A-Za-z0-9]+(?:[+*/-][A-Za-z0-9]+)*", content)
            and (len(content) == 1 or re.search(r"[+*/-]|ge|le", content))
        )
        if not depth and not (pos and line[pos - 1] == "]") and math:
            result.append("$" + restore_math(content) + "$")
        else:
            result.append(whole)
        pos = end
    return "".join(result)


def restore_delimiters(value: str) -> str:
    """Recover visible set braces in identifiable set/min/max notation."""
    stack = []
    escape = set()
    for pos, char in enumerate(value):
        if pos and value[pos - 1] == "\\":
            continue
        if char == "{":
            stack.append(pos)
        elif char == "}" and stack:
            start = stack.pop()
            content = value[start + 1 : pos]
            prefix = value[:start]
            if re.search(r"\\(?:in|min|max|setminus|cap)\s*$|#$", prefix) or re.match(
                r"[a-zA-Z](?:_[a-zA-Z])?:", content
            ):
                escape.update((start, pos))
    value = "".join(("\\" if i in escape else "") + c for i, c in enumerate(value))
    return re.sub(r"(?<!\\)#", r"\\#", value)


def repair(raw: str) -> str:
    value = raw
    for char, letter in [("\b", "b"), ("\t", "t"), ("\v", "v"), ("\f", "f"), ("\r", "r")]:
        value = value.replace(char, "\\" + letter)
    # Newline is also a valid source byte. Restore only identified suffixes,
    # leaving standalone u and actual newlines before 'equiv' untouched.
    value = re.sub(r"\nu_", lambda _: r"\nu_", value)
    value = re.sub(r"\ne(?=[\s0-9])", lambda _: r"\ne ", value)
    value = value.replace("\notinmathbb", r"\notin\mathbb")
    value = value.replace("\nmid D", r"\nmid D")

    lines = value.splitlines()
    result = []
    in_display = False
    in_code = False
    for line in lines:
        if line.strip().startswith("```"):
            in_code = not in_code
            result.append(line)
        elif not in_code and line.strip() == "[":
            in_display = True
            result.append("```math")
        elif in_display and line.strip() == "]":
            in_display = False
            result.append("```")
        elif in_display:
            result.append(restore_math(line).rstrip())
        elif in_code:
            result.append(line)
        else:
            line = restore_inline(line)
            result.append(line.rstrip())
    if in_display:
        raise ValueError("Unclosed source display")
    # Copies live one directory deeper; preserve source-link destinations.
    value = "\n".join(result) + "\n"
    value = re.sub(
        r"```math\n(.*?)\n```", lambda m: "```math\n" + restore_delimiters(m[1]) + "\n```", value, flags=re.S
    )
    value = re.sub(r"\$([^$\n]+)\$", lambda m: "$" + restore_delimiters(m[1]) + "$", value)
    # Explicit, reviewable contextual reconstructions. These recover visible
    # singleton/fractional-part braces, multiplication spacing and cases rows.
    for old, new in [
        (r"K_R={j_0}", r"K_R=\{j_0\}"),
        (r"\theta_q:={q\alpha_0}", r"\theta_q:=\{q\alpha_0\}"),
        (r"\frac52,\frac", r"\frac52\,\frac"),
        (r"\frac{3,2^", r"\frac{3\,2^"),
        ("\\frac{\\Lambda x}{3},\n2^", "\\frac{\\Lambda x}{3}\\,\n2^"),
        (r"\right\rceil,,", r"\right\rceil,\,"),
    ]:
        value = value.replace(old, new)
    value = re.sub(r"(?<!\\)\\\[(\d+mm)\]", lambda m: "\\\\[" + m[1] + "]", value)
    value = value.replace(r"!\left", r"\!\left")
    value = re.sub(
        r"\]\(([^)]+)\)", lambda m: m[0] if "://" in m[1] or m[1].startswith("#") else "](" + "../" + m[1] + ")", value
    )
    return value


def main() -> None:
    audit = []
    for agent in ("RABT6", "COBR5", "FALC6"):
        source = ROUND / f"2026-09-28-cr07-{agent}-01-work.md"
        data = source.read_bytes()
        if hashlib.sha256(data).hexdigest() != EXPECTED[agent]:
            raise ValueError(f"Source changed since repair baseline: {source}")
        raw = data.decode("utf-8")
        repaired = repair(raw)
        header = (
            f"# {agent} — candidate transport-repaired reading copy\n\n"
            "Status: reconstructed text; independent semantic review pending.\n"
            "This copy does not adopt the historical proof/status claims below.\n"
            f"Source: [unchanged original](../{source.name}).\n"
            f"Source SHA-256: `{hashlib.sha256(data).hexdigest()}`.\n"
            "Repair policy, residual holds and validation: "
            "[CINT7/02](../2026-09-29-cr07-CINT7-02-rev.md).\n\n---\n\n"
        )
        output = HERE / f"{agent}-repaired.md"
        output.write_text(header + repaired, encoding="utf-8")
        # The exact original and output are pinned; the unified diff preserves
        # every reconstruction and every unchanged mathematical coefficient.
        import difflib

        literal_raw = "".join(f"\\x{ord(c):02x}" if ord(c) < 32 and c != "\n" else c for c in raw)
        diff = "".join(
            difflib.unified_diff(
                literal_raw.splitlines(keepends=True),
                repaired.splitlines(keepends=True),
                fromfile=source.name,
                tofile=output.name,
            )
        )
        diff = re.sub(r" +(?=\n|$)", lambda m: r"\x20" * len(m[0]), diff)
        (HERE / f"{agent}-repair.diff").write_text(diff, encoding="utf-8")
        audit.append(
            {
                "source": source.name,
                "source_sha256": hashlib.sha256(data).hexdigest(),
                "output": output.name,
                "output_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
                "source_control_bytes": {hex(ord(c)): raw.count(c) for c in "\b\t\v\f\r" if c in raw},
                "math_blocks": repaired.count("```math"),
                "hold": "Independent equation-by-equation semantic review; punctuation and lost set delimiters",
            }
        )
    (HERE / "repairs.json").write_text(json.dumps(audit, indent=2) + "\n")


if __name__ == "__main__":
    main()
