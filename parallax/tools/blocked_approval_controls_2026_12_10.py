"""Authored local countercontrols, not an invocation of a vendor SDK."""
import json,sqlite3,tempfile
from pathlib import Path
from contextlib import closing
from datetime import datetime,timezone
def run():
 rows=[]
 with tempfile.TemporaryDirectory(prefix='approval-control-') as folder:
  path=Path(folder)/'effects.sqlite'
  with closing(sqlite3.connect(path)) as db,db:db.execute('CREATE TABLE effects (id TEXT PRIMARY KEY)')
  for stage in ('before_marker','hook_failed','effect_committed','output_committed'):
   with closing(sqlite3.connect(path)) as db,db:
    db.execute('DELETE FROM effects')
    if stage in ('effect_committed','output_committed'):db.execute('INSERT INTO effects VALUES (?)',('effect-1',))
   with closing(sqlite3.connect(path)) as reader:count=reader.execute('SELECT COUNT(*) FROM effects').fetchone()[0]
   rows.append({'stage':stage,'executed_marker':stage!='before_marker','body_entered':stage in ('effect_committed','output_committed'),'output_committed':stage=='output_committed','reopened_sink_rows':count})
 approvals=[{'scope':'child-A','leaf':'same','outer':'outer-A','blocked':True},{'scope':'child-B','leaf':'same','outer':'outer-B','blocked':False}]
 assert rows[1]['executed_marker'] and rows[1]['reopened_sink_rows']==0
 assert rows[2]['executed_marker'] and rows[2]['reopened_sink_rows']==1 and not rows[2]['output_committed']
 assert len({(x['scope'],x['leaf']) for x in approvals})==2 and len({x['leaf'] for x in approvals})==1
 return {'observed_at':datetime.now(timezone.utc).isoformat(),'effect_controls':rows,'scoped_approvals':approvals,'assertions':3,'boundary':'Authored controls; real local SQLite commits and reopened reads; no vendor SDK or real external effect sink; shared producer and semantic assumptions'}
if __name__=='__main__':print(json.dumps(run(),indent=2))
