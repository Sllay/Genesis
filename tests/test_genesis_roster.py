import unittest

from scripts import genesis_roster as r


def entry(cid, uid, *, minute=1, body=r.COMMAND, association="COLLABORATOR",
          kind="User", edited=False, login=None):
    timestamp = f"2026-12-07T11:{minute:02}:00Z"
    return {
        "id": cid, "user": {"id": uid, "login": login or f"user-{uid}", "type": kind},
        "body": body, "author_association": association,
        "created_at": timestamp, "updated_at": "" if edited else timestamp,
    }


def receipt(cid, rid, uid, key, **kwargs):
    return entry(cid, r.BOT_ID, body=r.record(rid, uid, key), kind="Bot",
                 login="github-actions[bot]", **kwargs)


class RosterTests(unittest.TestCase):
    def plan(self, comments, allowed=None):
        return list(r.plan(comments, lambda login, uid: allowed is None or uid in allowed))

    def test_allocates_d_and_e_by_timestamp_then_comment_id(self):
        self.assertEqual(self.plan([entry(8, 20), entry(2, 22), entry(1, 21, minute=4)]),
                         [(2, 22, "D"), (8, 20, "E"), (1, 21, "F")])

    def test_retry_keeps_letter_and_skips_processed_request(self):
        self.assertEqual(self.plan([entry(1, 21), receipt(2, 1, 21, "D"),
                                    entry(3, 21), entry(4, 22)]),
                         [(3, 21, "D"), (4, 22, "E")])

    def test_c_requires_eligible_github_account(self):
        c = entry(1, 356778599)
        self.assertEqual(self.plan([c], set()), [])
        self.assertEqual(self.plan([c]), [(1, 356778599, "C")])

    def test_identity_and_command_validation(self):
        self.assertEqual(self.plan([
            entry(1, r.OWNER_ID), entry(2, 21, edited=True),
            entry(3, 22, association="NONE"), entry(4, 23, kind="Bot"),
            entry(5, 24, body=r.COMMAND + " "), entry(6, 25, login="../fake"),
            entry(7, 26), entry(8, 27)], {27}), [(8, 27, "D")])

    def test_nonbot_marker_is_ignored(self):
        fake = entry(1, 92, body=r.record(5, 90, "D"))
        self.assertEqual(self.plan([fake, entry(6, 50)]), [(6, 50, "D")])

    def test_trusted_conflicting_or_mutated_markers_fail_closed(self):
        cases = [
            [receipt(1, 91, 50, "A")],
            [receipt(1, 91, 50, "D"), receipt(2, 92, 51, "D")],
            [receipt(1, 91, 50, "D"), receipt(2, 92, 50, "E")],
            [receipt(1, 91, 50, "D"), receipt(2, 91, 50, "D")],
            [receipt(1, 91, 50, "D", edited=True)],
        ]
        for comments in cases:
            with self.subTest(comments=comments), self.assertRaises(ValueError):
                self.plan(comments + [entry(95, 60)])

    def test_live_permission_must_match_actor_id(self):
        response = {"permission": "write", "user": {"id": 123}}
        self.assertTrue(r.verified(response, 123))
        self.assertFalse(r.verified(response, 124))
        self.assertFalse(r.verified({"permission": "triage", "user": {"id": 123}}, 123))

    def test_canonical_issue_must_be_owned_open_and_not_a_pr(self):
        valid = {"number": 17, "state": "open", "user": {"id": r.OWNER_ID, "type": "User"}}
        r.validate_issue(valid)
        for changes in ({"number": 18}, {"state": "closed"}, {"pull_request": {}},
                        {"user": {"id": 900, "type": "User"}}):
            with self.assertRaises(ValueError):
                r.validate_issue(valid | changes)

    def test_letters_roll_over_and_never_reuse_lost_slots(self):
        self.assertEqual(r.letter(26), "Z")
        self.assertEqual(r.letter(27), "AA")
        self.assertEqual(r.index("AB"), 28)
        self.assertEqual(self.plan([receipt(1, 91, 50, "Z"), entry(2, 51)]),
                         [(2, 51, "AA")])
