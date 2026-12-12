import json,sys,platform,hashlib
from datetime import datetime,timezone

def trial(policy,swap):
    state={'target':'inside','generation':1}
    before=dict(state)
    admitted=True if policy=='lexical_only' else before['target']=='inside'
    if swap:state.update(target='outside',generation=2)
    reads=[]
    if admitted:
        if policy!='compare_and_read' or state==before:
            reads.append(state['target'])
    return {'policy':policy,'swap_after_check':swap,'precheck':before,'at_read':dict(state),'admitted':admitted,'read_targets':reads,'outside_reads':reads.count('outside'),'completed':bool(reads)}

rows=[trial(p,s) for p in ('lexical_only','resolved_precheck','compare_and_read') for s in (False,True)]
assert [r['outside_reads'] for r in rows]==[0,1,0,1,0,0]
assert [r['completed'] for r in rows]==[True,True,True,True,True,False]
print(json.dumps({'observed_at':datetime.now(timezone.utc).isoformat(),'environment':{'python':sys.version,'platform':platform.platform()},'scope':'AUTHORED_DICTIONARY_MODEL_NO_FILESYSTEM_OR_VENDOR_SDK','rows':rows,'independent_verifier':'NOT_EXECUTED','input_identity':'three policies x unchanged/swapped generation; same inside/outside constants'},sort_keys=True))
