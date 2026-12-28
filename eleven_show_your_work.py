#!/usr/bin/env python3
"""ELEVEN Show Your Work: Meko shared traces sealed by a hash chain."""
import argparse, hashlib, json, subprocess, sys, tempfile
from pathlib import Path
CLIENT=Path.home()/"workspace/custom-connectors/custom.meko/bin/client.py"
DATAPACK_ID="d7c65f61-b32e-4863-a8b7-873c59e9418e"
LEDGER=Path(__file__).with_name("sealed_ledger.jsonl")
STATE=Path(__file__).with_name("run_state.json")

def meko(name,args):
    with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
        json.dump(args,f); path=f.name
    out=subprocess.run([sys.executable,str(CLIENT),"call-tool","--name",name,"--arguments-file",path],text=True,capture_output=True,timeout=90)
    if out.returncode: raise RuntimeError(out.stderr.strip() or out.stdout.strip())
    result=json.loads(out.stdout)
    text=result["content"][0]["text"]
    try: return json.loads(text)
    except json.JSONDecodeError: return text

def seal(entry):
    prev="GENESIS"
    if LEDGER.exists() and LEDGER.read_text().strip():
        prev=json.loads(LEDGER.read_text().strip().splitlines()[-1])["seal"]
    body={**entry,"prev_seal":prev}
    canonical=json.dumps(body,sort_keys=True,separators=(",",":")).encode()
    body["seal"]=hashlib.sha256(canonical).hexdigest()
    with LEDGER.open("a") as f:f.write(json.dumps(body,sort_keys=True)+"\n")
    return body

def verify():
    prev="GENESIS"; count=0
    if not LEDGER.exists(): return {"ok":True,"entries":0}
    for line in LEDGER.read_text().splitlines():
        if not line.strip():continue
        e=json.loads(line); seal_value=e.pop("seal")
        if e["prev_seal"]!=prev:return {"ok":False,"entries":count,"error":"prev_seal mismatch"}
        calc=hashlib.sha256(json.dumps(e,sort_keys=True,separators=(",",":")).encode()).hexdigest()
        if calc!=seal_value:return {"ok":False,"entries":count,"error":"seal mismatch"}
        prev=seal_value;count+=1
    return {"ok":True,"entries":count,"head":prev}

def run(crash=False):
    state=json.loads(STATE.read_text()) if STATE.exists() else {}
    if not state.get("conversation_id"):
        conv=meko("conversation_create",{"agent_id":"eleven:show-your-work","title":"ELEVEN Show Your Work field job","datapack_id":DATAPACK_ID,"metadata":json.dumps({"theme":"07 Show Your Work","system":"ELEVEN"})})
        state={"conversation_id":conv["id"],"step":0};STATE.write_text(json.dumps(state,indent=2))
    cid=state["conversation_id"]
    steps=[
      ("Planner","Saw a field job: restore offline comms after storm damage.","Chose two-node LoRa store-and-forward test before live deployment.","Rejected cloud-only relay.","Offline survival is the requirement; cloud fails when infrastructure is down."),
      ("Builder","Saw Planner trace in shared Meko memory and the sealed ledger head.","Built node A base and node B field unit with antenna-before-power rule.","Rejected powering radios before antennas.","Protects hardware and makes the test repeatable."),
      ("Checker","Saw Builder trace, rejected options, and seal chain.","Verified why each choice was made and resumed from the last sealed step after interruption.","Rejected restarting from memory alone.","The trace proves the reason; the seal proves it was not quietly rewritten."),
    ]
    done=[]
    for i,(agent,saw,chose,rejected,why) in enumerate(steps):
        if i<state.get("step",0):continue
        trace={"agent":agent,"saw":saw,"chose":chose,"rejected":rejected,"why":why,"conversation_id":cid}
        sealed=seal(trace)
        msg=meko("conversation_add_message",{"conversation_id":cid,"agent_id":"eleven:show-your-work","datapack_id":DATAPACK_ID,"input":f"{agent}: why did you do that?","output":f"Saw: {saw} Chose: {chose} Rejected: {rejected} Why: {why} ELEVEN seal: {sealed['seal']}","reasoning":why,"plan":[chose,rejected]})
        mem=meko("memory_add",{"conversation_id":cid,"agent_id":f"eleven:{agent.lower()}","datapack_id":DATAPACK_ID,"text":json.dumps(sealed,sort_keys=True),"metadata":json.dumps({"theme":"07","agent":agent,"seal":sealed["seal"]})})
        state["step"]=i+1;STATE.write_text(json.dumps(state,indent=2));done.append({"agent":agent,"seal":sealed["seal"],"meko_message":msg,"meko_memory":mem})
        if crash and i==0:
            return {"status":"crashed_after_planner","conversation_id":cid,"done":done,"verify":verify(),"resume":"run again without --crash"}
    search=meko("memory_search",{"conversation_id":cid,"agent_id":"eleven:checker","datapack_id":DATAPACK_ID,"query":"Why was cloud-only relay rejected and what seal proves the Planner decision?","limit":5})
    return {"status":"complete","conversation_id":cid,"done":done,"verify":verify(),"meko_search":search}

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--crash",action="store_true");ap.add_argument("--verify",action="store_true");a=ap.parse_args()
    print(json.dumps(verify() if a.verify else run(a.crash),indent=2))
