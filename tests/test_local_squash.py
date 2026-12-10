"""Local squash receipts prove exact bytes and lineage before recovery releases custody."""
import importlib.util
import pathlib
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'frontier/tools' / (name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


f = load('frontier')
c = load('continuation')
p = load('pressure_relief')


class LocalSquash(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.repo = pathlib.Path(self.tmp.name)
        self.git('init', '-q', '-b', 'master')
        self.git('config', 'user.name', 'Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        (self.repo / 'base').write_text('base\n')
        self.git('add', '.')
        self.git('commit', '-qm', 'base')
        self.base = self.git('rev-parse', 'HEAD')
        self.git('checkout', '-qb', 'work')
        (self.repo / 'record').write_text('pinned source\n')
        self.git('add', '.')
        self.git('commit', '-qm', 'contribution')
        self.head = self.git('rev-parse', 'HEAD')
        self.tree = self.git('rev-parse', 'HEAD^{tree}')
        self.git('checkout', '-q', 'master')
        self.pr = {'number': 7, 'head': {'sha': self.head}, 'base': {'ref': 'master', 'repo': {'full_name': 'fixture/repo'}},
                   'state': 'closed', 'merged': False, 'body': 'Claim: pin-source', 'draft': False}
        self.addCleanup(patch.stopall)
        patch.object(f, 'REPO', self.repo).start()
        patch.object(f, 'github_repository', return_value='fixture/repo').start()
        patch.object(f, '_fetch_master', return_value=(True, '')).start()

    def git(self, *args, inp=None):
        r = subprocess.run(['git', '-C', str(self.repo), *args], input=inp,
                           text=True, capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout.strip()

    def receipt(self, *, head=None, base=None, tree=None, claim='pin-source',
                actual_tree=None, extra='', publish=True):
        msg = (f'Squash contribution\n\nMatlas-PR: 7\nMatlas-Head: {head or self.head}\n'
               f'Matlas-Base: {base or self.base}\nMatlas-Claim: {claim}\n'
               f'Matlas-Tree: {tree or self.tree}\n{extra}')
        commit = self.git('commit-tree', actual_tree or self.tree, '-p', self.base, inp=msg)
        if publish:
            self.git('update-ref', 'refs/remotes/origin/master', commit)
        return commit

    def test_receipt_recovers_exact_squash_and_continuation(self):
        commit = self.receipt()
        result = f.normalise_local_squash(self.pr)
        self.assertTrue(result['merged'])
        self.assertFalse(result['api_merged'])
        self.assertFalse(self.pr['merged'])
        self.assertEqual(result['merge_commit_sha'], commit)
        patch.object(f, 'read_pr', return_value=result).start()
        self.assertEqual(f.check_review_pr('pin-source', 7, self.head, merged=True), result)
        self.assertTrue(p.pr_merged(f, 7))
        probe = c.pr_probe_from(lambda n: result, lambda sha: ('failure', None))
        self.assertEqual(probe(('merged', {'pr': 7, 'sha': self.head})).state, 'ready')
        self.assertEqual(probe(('merged', {'pr': 7, 'sha': 'a' * 40})).state, 'superseded')
        lease = {'phase': 'integration', 'pr': 7, 'pr_head': self.head}
        patch.object(f, 'holds', return_value={'pin-source': ('tip', lease)}).start()
        write = patch.object(f, 'write_lease', return_value=(True, '')).start()
        f.finish_review('pin-source', 7, self.head)
        self.assertEqual(write.call_args.args[1]['terminal'], commit)
        with self.assertRaises(SystemExit):
            f.finish_review('pin-source', 7, self.head, cancelled=True)

    def test_missing_or_unreachable_receipt_is_not_integration(self):
        self.receipt(publish=False)
        self.git('update-ref', 'refs/remotes/origin/master', self.base)
        self.assertIs(f.normalise_local_squash(self.pr), self.pr)
        result = c.pr_probe_from(lambda n: self.pr, lambda sha: ('success', None))
        self.assertEqual(result(('merged', {'pr': 7, 'sha': self.head})).state, 'superseded')

    def test_changed_api_head_fails_closed(self):
        self.receipt()
        self.pr['head']['sha'] = self.base
        with self.assertRaisesRegex(SystemExit, 'disagrees'):
            f.normalise_local_squash(self.pr)

    def test_missing_claim_or_wrong_repository_fails_closed(self):
        self.receipt()
        for pr in ({**self.pr, 'body': ''},
                   {**self.pr, 'base': {'ref': 'master', 'repo': {'full_name': 'other/repo'}}}):
            with self.subTest(pr=pr), self.assertRaises(SystemExit):
                f.normalise_local_squash(pr)

    def test_reconciliation_uses_merge_not_cancellation(self):
        commit = self.receipt()
        result = f.normalise_local_squash(self.pr)
        patch.object(f, 'read_pr', return_value=result).start()
        finish = patch.object(f, 'finish_review').start()
        patch.object(f, 'holds', return_value={}).start()
        lease = {'phase': 'integration', 'pr': 7, 'pr_head': self.head,
                 'expires': '2999-01-01T00:00:00+00:00'}
        f.reconcile_integrations({'pin-source': ('tip', lease)}, fetch_master=False)
        finish.assert_called_once_with('pin-source', 7, self.head, cancelled=False)
        write = patch.object(f, 'write_lease', return_value=(True, '')).start()
        self.assertTrue(f._release_terminal_ordinary('pin-source', 'tip', {'base': self.base},
                        {'id': 'pin-source', 'status': 'done', 'pr': 7}))
        self.assertEqual(write.call_args.args[1]['terminal'], commit)

    def test_wrong_claim_or_base_or_tree_fails_closed(self):
        for fields in ({'claim': 'other'}, {'base': self.head}, {'tree': 'a' * 40},
                       {'extra': 'Matlas-Head: ' + self.head + '\n'}):
            with self.subTest(fields=fields):
                self.receipt(**fields)
                with self.assertRaises(SystemExit):
                    f.normalise_local_squash(self.pr)

    def test_self_attested_changed_tree_is_rejected(self):
        wrong = self.git('rev-parse', self.base + '^{tree}')
        self.receipt(tree=wrong, actual_tree=wrong)
        with self.assertRaisesRegex(SystemExit, 'conflict-free exact-head'):
            f.normalise_local_squash(self.pr)

    def test_updated_master_merges_without_losing_other_work(self):
        (self.repo / 'independent').write_text('another contribution\n')
        self.git('add', '.')
        self.git('commit', '-qm', 'another contribution')
        self.base = self.git('rev-parse', 'HEAD')
        self.tree = self.git('merge-tree', '--write-tree', self.base, self.head)
        self.receipt()
        self.assertTrue(f.normalise_local_squash(self.pr)['merged'])

    def test_conflict_resolution_in_squash_is_rejected(self):
        (self.repo / 'record').write_text('conflicting contribution\n')
        self.git('add', '.')
        self.git('commit', '-qm', 'conflict')
        self.base = self.git('rev-parse', 'HEAD')
        self.receipt()
        with self.assertRaisesRegex(SystemExit, 'conflict-free exact-head'):
            f.normalise_local_squash(self.pr)

    def test_api_merged_and_open_prs_keep_existing_path(self):
        for pr in ({**self.pr, 'merged': True}, {**self.pr, 'state': 'open'}):
            self.assertIs(f.normalise_local_squash(pr), pr)

    def test_unreadable_origin_is_not_cancellation(self):
        patch.object(f, '_fetch_master', side_effect=SystemExit('fetch failed')).start()
        with self.assertRaises(SystemExit):
            f.normalise_local_squash(self.pr)


if __name__ == '__main__':
    unittest.main()
