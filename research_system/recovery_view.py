"""Bounded, verbatim recovery views for known campaign archive layouts.

A view is a routing aid, never a complete proof or authority to skip local rules.
Unknown layouts fail closed. No scientific data is altered.
"""
import re

# These policies describe observed archive organization, not scientific priority.
POLICIES = {
    "arithmetic-spectra": ("last", r"^## B\d+\b"),
    "arithmetic-predictability": ("first", r"^# Live handoff\b"),
    "rank-boundary-realizability": ("first", r"^# "),
    "quantum-thermalization": ("first", r"^# Live handoff\b"),
    "tddft-memory": ("last", r"^# T\d+\b"),
}


def select_view(campaign, content, limit):
    """Return (verbatim text, first line, last line, disposition).

    Match only complete Markdown sections; ignore headings in fenced code.
    A missing/oversize selected section returns no text rather than a stale one.
    """
    if limit < 1:
        raise ValueError("limit must be positive")
    lines = content.splitlines(keepends=True)
    policy = POLICIES.get(campaign)
    if policy is None:
        if len(content) <= limit:
            return content, 1, len(lines), "full"
        return "", 0, 0, "unknown_layout"
    direction, pattern = policy
    headings = []
    fence = None
    for i, line in enumerate(lines):
        f = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if f:
            mark, tail = f.groups()
            if fence is None:
                fence = mark
            elif mark[0] == fence[0] and len(mark) >= len(fence) and not tail.strip():
                fence = None
            continue
        if fence is None:
            h = re.match(r"^(#{1,6})\s+", line)
            if h:
                headings.append((i, len(h.group(1))))
    matches = [(i, level) for i, level in headings if re.match(pattern, lines[i])]
    if not matches or (direction == "first" and matches[0] != headings[0]):
        return "", 0, 0, "missing_checkpoint"
    start, level = matches[0 if direction == "first" else -1]
    end = next((i for i, d in headings if i > start and d <= level), len(lines))
    # Some prepend-style handoffs have an explicit previous-handoff marker.
    if direction == "first":
        end = next((i for i, _ in headings if start < i < end
                    and lines[i].strip().lower() == "## previous handoff"), end)
    view = "".join(lines[start:end])
    if len(view) > limit:
        return "", start + 1, end, "checkpoint_oversize"
    if fence is not None and end == len(lines):
        return "", start + 1, end, "unclosed_fence"
    return view, start + 1, end, "section"


if __name__ == "__main__":
    import unittest

    class ViewTests(unittest.TestCase):
        def test_prepend(self):
            s = "# Live handoff A51\nnew\n# Live handoff A50\nold\n"
            self.assertEqual(select_view("arithmetic-predictability", s, 100),
                             ("# Live handoff A51\nnew\n", 1, 2, "section"))

        def test_append(self):
            s = "# T28\nold\n# T29\n## proof\nnew\n"
            self.assertEqual(select_view("tddft-memory", s, 100),
                             ("# T29\n## proof\nnew\n", 3, 5, "section"))

        def test_fenced_heading(self):
            s = "## B48\n```\n## B99\n```\nnew\n"
            self.assertEqual(select_view("arithmetic-spectra", s, 100)[0], s)

        def test_no_stale_fallback(self):
            s = "# T28\nold\n# T29\n" + "x" * 100
            self.assertEqual(select_view("tddft-memory", s, 30)[3], "checkpoint_oversize")

        def test_missing_policy_marker(self):
            self.assertEqual(select_view("tddft-memory", "# Unknown\n", 100)[3], "missing_checkpoint")

        def test_unknown_layout(self):
            self.assertEqual(select_view("unknown", "abc", 3)[3], "full")
            self.assertEqual(select_view("unknown", "abc", 2)[3], "unknown_layout")

        def test_previous_marker(self):
            s = "# Live handoff\ncurrent\n## Previous handoff\nold\n"
            self.assertEqual(select_view("quantum-thermalization", s, 100)[0],
                             "# Live handoff\ncurrent\n")

        def test_rank_prepend(self):
            s = "# New\nlatest\n# Old\nolder\n"
            self.assertEqual(select_view("rank-boundary-realizability", s, 100)[0], "# New\nlatest\n")

        def test_unrecognized_new_prepend(self):
            s = "# New format\nnew\n# Live handoff A50\nold\n"
            self.assertEqual(select_view("arithmetic-predictability", s, 100)[3], "missing_checkpoint")

        def test_fenced_previous_marker(self):
            s = "# Live handoff\n```\n## Previous handoff\n```\ncurrent\n"
            self.assertEqual(select_view("quantum-thermalization", s, 100)[0], s)

        def test_unclosed_fence(self):
            self.assertEqual(select_view("tddft-memory", "# T29\n```\n", 100)[3], "unclosed_fence")

    unittest.main()
