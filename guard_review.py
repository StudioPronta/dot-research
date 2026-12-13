"""Refuse local pushes of revision histories containing private root review notes."""
import subprocess,sys
def git(*args):
    return subprocess.check_output(['git',*args],text=True).strip()
def check(oid):
    if not oid.strip('0'):return
    commit=git('rev-parse','--verify',oid+'^{commit}')
    if git('rev-list','--full-history','-1',commit,'--','REVIEW.md'):
        raise SystemExit('Push blocked: local history contains private REVIEW.md')
if __name__=='__main__':
    for line in sys.stdin:
        check(line.split()[1])
