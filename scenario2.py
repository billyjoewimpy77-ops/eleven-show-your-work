import json,time
from eleven_show_your_work import meko,seal,verify,DATAPACK_ID
conv=meko('conversation_create',{'agent_id':'eleven:show-your-work','title':'ELEVEN Show Your Work clinic power scenario','datapack_id':DATAPACK_ID})
cid=conv['id'];steps=[
('Planner','Saw rural clinic loses grid power during heat wave.','Chose battery plus solar island mode for medicine fridge and lights.','Rejected generator-only plan.','Fuel delivery can fail; silent stored power protects medicine first.'),
('Builder','Saw Planner trace and fridge load limit in Meko.','Built load-shed order fridge, lights, radio, then comfort cooling.','Rejected running every load at once.','Priority loads survive longer on stored energy.'),
('Checker','Saw both traces and seal chain.','Verified medicine-first reason and resume point.','Rejected trusting a summary without seals.','Audit needs original reasons, not a rewritten story.')]
for agent,saw,chose,rejected,why in steps:
 e=seal({'agent':agent,'scenario':'clinic-power','saw':saw,'chose':chose,'rejected':rejected,'why':why,'conversation_id':cid})
 meko('conversation_add_message',{'conversation_id':cid,'agent_id':'eleven:show-your-work','datapack_id':DATAPACK_ID,'input':f'{agent}: why?','output':json.dumps(e),'reasoning':why})
 meko('memory_add',{'conversation_id':cid,'agent_id':f'eleven:{agent.lower()}','datapack_id':DATAPACK_ID,'text':json.dumps(e,sort_keys=True)})
start=time.time();search=meko('memory_search',{'conversation_id':cid,'agent_id':'eleven:checker','datapack_id':DATAPACK_ID,'query':'Why medicine fridge before comfort cooling clinic power?','limit':5});elapsed=time.time()-start
metrics={'scenario':'clinic-power','conversation_id':cid,'agents':3,'sealed_entries_total':verify()['entries'],'verify':verify(),'memory_search_seconds':round(elapsed,3),'search_result_chars':len(json.dumps(search)),'estimated_search_tokens_chars_div_4':round(len(json.dumps(search))/4)}
open('metrics.json','w').write(json.dumps(metrics,indent=2));print(json.dumps(metrics,indent=2))
