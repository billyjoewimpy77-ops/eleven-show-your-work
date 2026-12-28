import json,time
from eleven_show_your_work import meko,DATAPACK_ID,verify
queries=['Why reject cloud-only relay storm offline communications?','Why antenna before power LoRa nodes?','Why medicine fridge before comfort cooling clinic?','Why reject summary without seals audit?']
rows=[]
for q in queries:
 t=time.time();r=meko('memory_search',{'conversation_id':'41fe74fbe68d4948b14593023f317ba7','agent_id':'eleven:benchmark','datapack_id':DATAPACK_ID,'query':q,'limit':3});rows.append({'query':q,'seconds':round(time.time()-t,3),'result_chars':len(json.dumps(r)),'estimated_tokens':round(len(json.dumps(r))/4)})
out={'queries':rows,'average_seconds':round(sum(x['seconds'] for x in rows)/len(rows),3),'average_estimated_tokens':round(sum(x['estimated_tokens'] for x in rows)/len(rows)),'ledger':verify()}
open('benchmark.json','w').write(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
