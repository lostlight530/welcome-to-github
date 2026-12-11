import asyncio,json
from datetime import datetime,timezone
async def trial(guarded,repeated):
 started=asyncio.Event();dispose_started=asyncio.Event();release=asyncio.Event();disposed=[];requests=[]
 async def worker():
  started.set()
  try:await asyncio.Event().wait()
  finally:
   dispose_started.set()
   await release.wait()
   disposed.append('resource')
 task=asyncio.create_task(worker());await started.wait();immediate=False
 def cancel():
  nonlocal immediate
  requests.append('immediate')
  if guarded and immediate:return
  immediate=True;task.cancel()
 cancel();await dispose_started.wait()
 if repeated:cancel()
 release.set()
 try:await task
 except asyncio.CancelledError:cancelled=True
 else:cancelled=False
 return {'guarded':guarded,'repeated':repeated,'requests':len(requests),'cancel_requested':True,'disposal_started':dispose_started.is_set(),'disposed':len(disposed),'terminal_cancelled':cancelled}
async def main():
 rows=[await trial(g,r) for g,r in ((False,False),(False,True),(True,False),(True,True))]
 assert [x['disposed'] for x in rows]==[1,0,1,1]
 assert all(x['terminal_cancelled'] for x in rows)
 return {'observed_at':datetime.now(timezone.utc).isoformat(),'rows':rows,'assertions':{'expected_disposal_counts':True,'cancellation_preserved':True},'boundary':'Authored asyncio control, not upstream SDK runtime, real tool resource or external effect service. Same invocation and producer for both research interpretations.'}
if __name__=='__main__':print(json.dumps(asyncio.run(main()),indent=2))
