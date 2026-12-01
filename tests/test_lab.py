import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'tools'))
import lab_cli as lab
class OfflineCourseTests(unittest.TestCase):
    def test_baseline_has_findings(self):self.assertGreaterEqual(lab.inventory('baseline')['finding_count'],3)
    def test_hardened_reduces_findings(self):self.assertLess(lab.inventory('hardened')['finding_count'],lab.inventory('baseline')['finding_count'])
    def test_external_reviewer_baseline_overshared(self):self.assertEqual(lab.access(lab.accounts()['U05'],lab.resources('baseline')['D02'],'baseline')['decision'],'ALLOW')
    def test_external_reviewer_hardened_denied(self):self.assertEqual(lab.access(lab.accounts()['U05'],lab.resources('hardened')['D02'],'hardened')['decision'],'DENY')
    def test_mfa_enforced(self):self.assertEqual(lab.access(lab.accounts()['U04'],lab.resources('hardened')['D03'],'hardened')['decision'],'DENY')
    def test_dlp_case_block(self):self.assertEqual(next(x for x in lab.dlp('hardened')['cases'] if x['case_id']=='P02')['decision'],'BLOCK')
    def test_public_case_allowed(self):self.assertEqual(next(x for x in lab.dlp('hardened')['cases'] if x['case_id']=='P10')['decision'],'ALLOW')
    def test_audit_is_historical(self):self.assertEqual(lab.audit('baseline')['flagged_count'],lab.audit('hardened')['flagged_count'])
if __name__=='__main__':unittest.main()
