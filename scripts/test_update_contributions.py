import base64
import unittest
from urllib.parse import parse_qs, urlparse

from update_contributions import collect_pull_requests, kind_of, managed_contents, publish, PullRequest, render


README = """Backend story: protect unique inventory.
<!-- OSS:COUNTS:START -->
<!-- OSS:COUNTS:END -->
<!-- OSS:KINDS:START -->
<!-- OSS:KINDS:END -->
<!-- OSS:PROJECTS:START -->
<!-- OSS:PROJECTS:END -->
Manual credit: https://github.com/example/instructor/pull/999
Contact and personal projects stay here.
"""
CONFIG = {"owner": "imharjot"}
KINDS = {**CONFIG, "default_kind": "Wrong results", "kinds": [
    {"name": "Crashes", "title": r"\bpanic\w*"},
    {"name": "Terminal apps", "title": r"\bprompt\b", "topics": ["tui"]},
    {"name": "Wrong results"}]}


def raw_pr(repository="example/library", number=1, state="open", merged_at=None,
           private=False, author="imharjot"):
    return {"number": number, "title": "Fix a real bug", "state": state, "merged_at": merged_at,
            "user": {"login": author}, "base": {"repo": {"private": private,
            "full_name": repository, "owner": {"login": repository.split("/")[0]}}}}


class Catalog:
    def __init__(self, prs, *, incomplete=False, total=None):
        self.prs = prs
        self.incomplete = incomplete
        self.total = len(prs) if total is None else total
        self.calls = []

    def request(self, path):
        self.calls.append(path)
        if path.startswith("search/issues?"):
            page = int(parse_qs(urlparse(path).query)["page"][0])
            items = [{"html_url": f'https://github.com/{p["base"]["repo"]["full_name"]}/pull/{p["number"]}'}
                     for p in self.prs[(page - 1) * 100:page * 100]]
            return {"total_count": self.total, "incomplete_results": self.incomplete, "items": items}
        for pr in self.prs:
            if path.casefold() == f'repos/{pr["base"]["repo"]["full_name"]}/pulls/{pr["number"]}'.casefold():
                return pr
        raise AssertionError("Unexpected endpoint: " + path)


class ContributionTests(unittest.TestCase):
    def test_merge_adds_the_pr_and_updates_the_counts(self):
        before = render(README, [PullRequest("example/library", 1, "Fix", "open")], CONFIG)
        self.assertNotIn("/pull/1)", before)
        self.assertIn("[0 pull requests merged]", managed_contents(before)["COUNTS"])
        after = render(before, [PullRequest("example/library", 1, "Fix", "merged", "2026-10-22", "Go")], CONFIG)
        regions = managed_contents(after)
        self.assertIn("/pull/1)", regions["PROJECTS"])
        self.assertIn("[1 pull request merged]", regions["COUNTS"])

    def test_closed_without_merge_is_not_a_merged_contribution(self):
        after = render(README, [PullRequest("example/library", 1, "Fix", "closed")], CONFIG)
        self.assertNotIn("/pull/1)", after)
        self.assertIn("[0 pull requests merged]", after)

    def test_projects_are_grouped_by_language_with_the_largest_group_first(self):
        prs = [PullRequest("a/one", 1, "Fix", "merged", "2026-10-01", "PHP", 90000),
               PullRequest("b/two", 1, "Fix", "merged", "2026-10-02", "TypeScript", 100),
               PullRequest("c/three", 1, "Fix", "merged", "2026-10-03", "JavaScript", 30000),
               PullRequest("d/four", 1, "Fix", "merged", "2026-10-04", None)]
        config = {**CONFIG, "languages": {"TypeScript": "JS", "JavaScript": "JS"}}
        table = managed_contents(render(README, prs, config))["PROJECTS"]
        self.assertLess(table.index("**JS**"), table.index("**Other**"))
        self.assertLess(table.index("**Other**"), table.index("**PHP**"))
        self.assertLess(table.index("[three]"), table.index("[two]"))

    def test_several_prs_in_one_project_share_one_entry(self):
        prs = [PullRequest("example/library", n, "Fix", "merged", f"2026-10-0{n}", "Go") for n in (1, 2)]
        regions = managed_contents(render(README, prs, CONFIG))
        self.assertEqual(regions["PROJECTS"].count("[library]"), 1)
        self.assertIn("×2", regions["PROJECTS"])
        self.assertIn("into 1 project.", regions["COUNTS"])

    def test_a_fix_is_sorted_by_choice_then_title_then_topics_then_default(self):
        def kind(title, topics=(), **extra):
            return kind_of(PullRequest("a/one", 7, title, "merged", topics=topics), {**KINDS, **extra})
        self.assertEqual(kind("Stop panicking on empty input", ("tui",)), "Crashes")
        self.assertEqual(kind("Keep trailing spaces", ("tui",)), "Terminal apps")
        self.assertEqual(kind("Keep trailing spaces"), "Wrong results")
        self.assertEqual(kind("Stop panicking", kind_overrides={"a/one#7": "Types"}), "Types")
        self.assertEqual(kind("Stop panicking", kind_overrides={"a/one": "Types"}), "Types")
        self.assertIsNone(kind("docs(prompt): explain panics"))

    def test_a_new_merge_joins_its_row_with_its_language(self):
        first = [PullRequest("a/one", 1, "Fix a panic", "merged", "2026-10-01", "Go")]
        before = managed_contents(render(README, first, KINDS))["KINDS"]
        self.assertIn("| **Crashes** | Go | [one](https://github.com/a/one/pull/1) |", before)
        after = managed_contents(render(README, first + [
            PullRequest("b/two", 2, "Avoid panic", "merged", "2026-10-02", "Rust", 9000)], KINDS))["KINDS"]
        self.assertIn("| **Crashes** | Go, Rust | [two](https://github.com/b/two/pull/2) · [one]", after)
        self.assertNotIn("Terminal apps", after)

    def test_long_rows_name_the_best_known_projects_and_count_the_rest(self):
        prs = [PullRequest(f"a/r{n}", n, "Fix a panic", "merged", "2026-10-01", "Go", n * 5000) for n in range(1, 8)]
        table = managed_contents(render(README, prs, KINDS))["KINDS"]
        self.assertIn("[r7]", table)
        self.assertNotIn("[r2]", table)
        self.assertIn("and 2 more |", table)

    def test_manual_text_and_upstream_credit_are_unchanged(self):
        updated = render(README, [PullRequest("example/library", 1, "Fix", "open")], CONFIG)
        def without_generated(text):
            for name, content in managed_contents(text).items():
                start, end = f"<!-- OSS:{name}:START -->", f"<!-- OSS:{name}:END -->"
                first, last = text.index(start) + len(start), text.index(end)
                text = text[:first] + text[last:]
            return text
        self.assertEqual(without_generated(updated), without_generated(README))
        self.assertFalse(any("999" in text for text in managed_contents(updated).values()))

    def test_identical_data_produces_no_change(self):
        prs = [PullRequest("example/library", 1, "Fix", "open")]
        once = render(README, prs, CONFIG)
        self.assertEqual(render(once, prs, CONFIG), once)

    def test_missing_duplicate_reversed_or_overlapping_markers_fail(self):
        variants = [README.replace("<!-- OSS:COUNTS:END -->", ""),
                    README + "<!-- OSS:PROJECTS:START -->",
                    README.replace("<!-- OSS:COUNTS:START -->", "TEMP")
                          .replace("<!-- OSS:COUNTS:END -->", "<!-- OSS:COUNTS:START -->")
                          .replace("TEMP", "<!-- OSS:COUNTS:END -->"),
                    README.replace("<!-- OSS:COUNTS:END -->", "") + "<!-- OSS:COUNTS:END -->"]
        for text in variants:
            with self.subTest(text=text), self.assertRaises(ValueError):
                render(text, [], CONFIG)

    def test_untrusted_language_names_cannot_add_html_or_table_cells(self):
        updated = render(README, [PullRequest("example/library", 1, "Fix", "merged", "2026-10-22",
                                              '<img src=x> | [click](https://evil.example)')], CONFIG)
        self.assertNotIn("<img", updated)
        self.assertIn(r"\| \[click\]\(https://evil.example\)", updated)

    def test_all_search_pages_are_fetched_and_pr_state_is_authoritative(self):
        api = Catalog([raw_pr(number=n, state="closed", merged_at="2026-10-22") for n in range(1, 102)])
        prs = collect_pull_requests(api, "imharjot", README)
        self.assertEqual(len(prs), 101)
        self.assertTrue(all(pr.state == "merged" for pr in prs))
        self.assertEqual(len([p for p in api.calls if p.startswith("search/issues?")]), 2)
        self.assertTrue(any("pulls/101" in p for p in api.calls))

    def test_known_pr_is_checked_even_if_temporarily_missing_from_search(self):
        readme = render(README, [PullRequest("example/library", 1, "Fix", "merged", "2026-10-22")], CONFIG)
        class MissingFromSearch(Catalog):
            def request(self, path):
                if path.startswith("search/issues?"):
                    return {"total_count": 0, "incomplete_results": False, "items": []}
                return super().request(path)
        api = MissingFromSearch([raw_pr(state="closed", merged_at="2026-10-22")])
        prs = collect_pull_requests(api, "imharjot", readme)
        self.assertEqual(prs[0].state, "merged")
        self.assertNotIn("pulls/999", " ".join(api.calls))

    def test_full_final_search_page_does_not_request_a_page_past_the_limit(self):
        api = Catalog([raw_pr(number=n) for n in range(1, 1001)])
        self.assertEqual(len(collect_pull_requests(api, "imharjot", README)), 1000)
        searches = [p for p in api.calls if p.startswith("search/issues?")]
        self.assertEqual(len(searches), 10)

    def test_personal_and_private_repositories_are_excluded(self):
        api = Catalog([raw_pr("imharjot/project"), raw_pr("example/private", private=True), raw_pr()])
        prs = collect_pull_requests(api, "imharjot", README)
        self.assertEqual([p.repository for p in prs], ["example/library"])

    def test_case_differences_do_not_double_count_existing_links(self):
        readme = render(README, [PullRequest("Example/Library", 1, "Fix", "merged", "2026-10-22")], CONFIG)
        prs = collect_pull_requests(Catalog([raw_pr()]), "imharjot", readme)
        self.assertEqual(len(prs), 1)

    def test_incomplete_truncated_or_wrong_author_data_aborts(self):
        cases = [Catalog([], incomplete=True), Catalog([], total=1001),
                 Catalog([raw_pr()], total=2), Catalog([raw_pr(author="someone-else")])]
        for api in cases:
            with self.subTest(api=api), self.assertRaises(ValueError):
                collect_pull_requests(api, "imharjot", README)

    def test_failed_api_fetch_aborts_instead_of_emptying_lists(self):
        class Broken(Catalog):
            def request(self, path):
                if path.startswith("repos/"):
                    raise OSError("GitHub is temporarily unavailable")
                return super().request(path)
        with self.assertRaises(OSError):
            collect_pull_requests(Broken([raw_pr()]), "imharjot", README)

    def test_publish_uses_latest_manual_text_and_content_sha(self):
        current = README.replace("Backend story:", "A newer manual edit:")
        class Publisher:
            def __init__(self):
                self.writes = []
            def request(self, path, *, method="GET", data=None):
                if method == "GET":
                    return {"sha": "latest-sha", "content": base64.b64encode(current.encode()).decode()}
                self.writes.append(data)
                return {"commit": {"html_url": "https://github.com/imharjot/imharjot/commit/example"}}
        api = Publisher()
        self.assertTrue(publish(api, "imharjot/imharjot", [], CONFIG))
        self.assertEqual(api.writes[0]["sha"], "latest-sha")
        self.assertIn("A newer manual edit:", base64.b64decode(api.writes[0]["content"]).decode())

    def test_publish_skips_noop_commit(self):
        current = render(README, [], CONFIG)
        class Noop:
            def request(self, path, *, method="GET", data=None):
                self.assert_get(method)
                return {"sha": "unchanged", "content": base64.b64encode(current.encode()).decode()}
            def assert_get(self, method):
                if method != "GET":
                    raise AssertionError("No update should be sent")
        self.assertFalse(publish(Noop(), "imharjot/imharjot", [], CONFIG))


if __name__ == "__main__":
    unittest.main()
