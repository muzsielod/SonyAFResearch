#!/usr/bin/env python3
"""Read-only bounded Thumb CFG trace for selected A7/A7 II PhaseAF paths."""
import argparse, hashlib, json, re, struct
from collections import deque
from pathlib import Path

BASE=0x43541000
IMAGES={
 "a7":(10884172,"2718df780b9c8551fae20e836ce01b76bf5da94a3109c68990f095cdd3732a54","extracted/A7/decrypted/firmware.tar_unpacked/0700_part_image/dev/nflasha3_unpacked_unpacked/av-cam.bin"),
 "a7ii":(12127544,"412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4","extracted/A7M2/decrypted/fwtool_unpack_20261228_225805/firmware.tar_unpacked/0700_part_image/dev/nflasha3_unpacked_unpacked/av-cam.bin")}
METHODS={
 "a7":[("CPafStateS1E",5,0x570204),("CPafStateEnterE",10,0x570314)],
 "a7ii":[("CPafStateS1E",5,0x35CED4),("CPafStateTrackSelectE",1,0x35CEA8),("CPafStateEnterE",1,0x618F86),("CPafStateEyeFocusE",8,0x618FC8)]}
ROOTS={
 "a7":[("S1_slot5",0x570204),("selector_slot6",0x570340),("Enter_slot10",0x570314),("copy_helper",0x56EE78)],
 "a7ii":[("S1_slot5",0x35CED4),("S1_helper_2F09D0",0x2F09D0),("S1_helper_230CF4",0x230CF4),("state_init_5FEF66",0x5FEF66),("TrackSelect_slot1",0x35CEA8),("Enter_slot1",0x618F86),("shared_dispatcher_slot8",0x618FC8)]}
EDGES={
 "a7":[(0x570314,0x570328,0x56EE78),(0x570340,0x570348,0x56EE78),(0x570340,0x570352,0x56EE78)],
 "a7ii":[(0x35CED4,0x35CEFA,0x2F09D0),(0x35CED4,0x35CF10,0x230CF4),(0x35CED4,0x35CF34,0x230CF4),(0x35CEA8,0x35CEC0,0x5FEF66),(0x618F86,0x618F8E,0x5FEF66)]}

def sha(b): return hashlib.sha256(b).hexdigest()
def imm(ins):
 from capstone.arm_const import ARM_OP_IMM
 return next((int(o.imm) for o in ins.operands if o.type==ARM_OP_IMM),None)
def lit_addr(a,d): return ((a+4)&~3)+d
def cond(m): return m in {"cbz","cbnz","beq","bne","bcs","bcc","bmi","bpl","bvs","bvc","bhi","bls","bge","blt","bgt","ble","bhs","blo"}
def literal(image,ins):
 from capstone.arm_const import ARM_OP_MEM,ARM_REG_PC
 if not ins.mnemonic.lower().startswith("ldr") or len(ins.operands)<2:return None
 op=ins.operands[1]
 if op.type!=ARM_OP_MEM or op.mem.base!=ARM_REG_PC:return None
 cell=lit_addr(ins.address,int(op.mem.disp))
 value=struct.unpack_from("<I",image,cell)[0] if 0<=cell<=len(image)-4 else None
 return {"at":hex(ins.address),"cell":hex(cell),"value":hex(value) if value is not None else None,
         "image_offset":hex(value-BASE) if value is not None and BASE<=value<BASE+len(image) else None}
def trace(md,img,start):
 q=deque([start]); queued={start}; seen=set(); blocks=[]; calls=[]; transfers=[]; lits=[]
 while q and len(blocks)<48 and len(seen)<420:
  bs=q.popleft(); pc=bs; rows=[]
  while 0<=pc<len(img) and abs(pc-start)<=0x20000 and len(seen)<420 and pc not in seen:
   ins=next(iter(md.disasm(img[pc:min(pc+4,len(img))],pc,count=1)),None)
   if ins is None:break
   seen.add(pc); m=ins.mnemonic.lower(); op=ins.op_str
   rows.append({"address":hex(pc),"size":ins.size,"mnemonic":m,"op_str":op,"bytes":ins.bytes.hex()})
   lr=literal(img,ins)
   if lr:lits.append(lr)
   nxt=pc+ins.size
   if m in {"bl","blx"}:
    t=imm(ins); calls.append({"at":hex(pc),"mnemonic":m,"target":hex(t&~1) if t is not None else None,"kind":"direct" if t is not None else "indirect","operands":op});pc=nxt;continue
   if (m=="bx" and op.lower().replace(" ","")=="lr") or (m.startswith("pop") and "pc" in op.lower()):break
   if m in {"tbb","tbh"}:transfers.append({"at":hex(pc),"mnemonic":m,"kind":"table_dispatch","operands":op});break
   branch=(m.split(".")[0]=="b") or m in {"bx","bxj","cbz","cbnz"} or cond(m)
   if branch:
    t=imm(ins)
    if t is None:transfers.append({"at":hex(pc),"mnemonic":m,"kind":"indirect_branch","operands":op});break
    t &= ~1
    if 0<=t<len(img) and abs(t-start)<=0x20000 and t not in queued:q.append(t);queued.add(t)
    if cond(m):pc=nxt;continue
    break
   pc=nxt
  blocks.append({"start":hex(bs),"instructions":rows})
 return {"entry":hex(start),"block_count":len(blocks),"instruction_count":len(seen),"truncated":bool(q),
         "blocks":blocks,"direct_calls":calls,"other_transfers":transfers,"literals":lits}

def validate(cat,flow,model):
 found=[]
 allm=[]
 for obj in cat[model].get("typeinfo_objects_and_vtable_refs",[]):
  for ref in obj.get("references",[]):
   if ref.get("vtable_address_point_candidate"):
    for m in ref.get("method_pointer_candidates",[]):
     if m.get("code_offset_hex") and m.get("slot_index") is not None:
      allm.append((obj.get("name",""),int(m["slot_index"]),int(m["code_offset_hex"],0)))
 for frag,slot,off in METHODS[model]:
  hits=[n for n,s,o in allm if frag in n and s==slot and o==off]
  if not hits:raise ValueError(f"{model} RTTI method missing: {frag} slot {slot} {off:#x}")
  found.append({"class":frag,"slot":slot,"entry":hex(off),"matches":hits})
 edges={(int(f["seed"],0),int(c["instruction"],0),int(c["target"],0))
        for f in flow[model].get("functions",[]) for c in f.get("direct_calls",[])
        if c.get("call_kind")=="direct" and c.get("target")}
 checked=[]
 for edge in EDGES[model]:
  if edge not in edges:raise ValueError(f"{model} expected direct call missing: {edge}")
  checked.append([hex(x) for x in edge])
 return found,checked

def slots8(rows):
 unique={(int(x["address"],0),x.get("mnemonic"),x.get("op_str")):x for x in rows}
 rows=sorted(unique.values(),key=lambda x:int(x["address"],0));out=[]
 for i in range(len(rows)-2):
  a,b,c=rows[i:i+3]
  m1=re.fullmatch(r"\s*(r\d+),\s*\[r\d+\]\s*",a.get("op_str",""),re.I)
  if not m1 or a["mnemonic"]!="ldr":continue
  if int(b["address"],0)!=int(a["address"],0)+a["size"] or int(c["address"],0)!=int(b["address"],0)+b["size"]:continue
  m2=re.fullmatch(r"\s*(r\d+),\s*\["+m1.group(1)+r",\s*#(?:0x)?1c\]\s*",b.get("op_str",""),re.I)
  if not m2 or b["mnemonic"]!="ldr" or c["mnemonic"]!="blx":continue
  if c.get("op_str","").strip().lower()==m2.group(1).lower():
   out.append({"vptr_load":a["address"],"slot_load":b["address"],"indirect_call":c["address"],"slot_offset":"0x1c"})
 return out

def main():
 p=argparse.ArgumentParser()
 for n in ("a7","a7ii","catalogue","codeflow","output-prefix"):p.add_argument("--"+n,type=Path,required=True)
 a=p.parse_args()
 try:
  from capstone import Cs,CS_ARCH_ARM,CS_MODE_THUMB,__version__
  cr=a.catalogue.read_bytes();fr=a.codeflow.read_bytes();cat=json.loads(cr.decode("utf-8-sig"));flow=json.loads(fr.decode("utf-8-sig"))
  md=Cs(CS_ARCH_ARM,CS_MODE_THUMB);md.detail=True
  r={"schema_version":1,"tool":{"name":Path(__file__).name,"version":"1.0.0","sha256":sha(Path(__file__).read_bytes()),"capstone":__version__},
     "catalogue_sha256":sha(cr),"codeflow_sha256":sha(fr),"scope":"Read-only bounded Thumb CFG from justified roots; no whole-image sweep."}
  for model,path in (("a7",a.a7),("a7ii",a.a7ii)):
   size,digest,rel=IMAGES[model];img=path.read_bytes()
   if len(img)!=size or sha(img)!=digest:raise ValueError(model+" AV-CAM size/hash mismatch")
   if cat[model]["file_size"]!=size or cat[model]["sha256"].lower()!=digest:raise ValueError(model+" RTTI report/image mismatch")
   if flow[model]["avcam_size"]!=size or flow[model]["sha256"].lower()!=digest:raise ValueError(model+" codeflow report/image mismatch")
   vm,ve=validate(cat,flow,model);fns=[]
   for key,off in ROOTS[model]:fns.append({"key":key,**trace(md,img,off)})
   prior=[row for fn in flow[model].get("functions",[]) for row in fn.get("disassembly",[])]
   traced=[row for fn in fns for block in fn["blocks"] for row in block["instructions"]]
   r[model]={"label":"A7" if model=="a7" else "A7 II","input":{"size":size,"sha256":digest,"verified":True,"path":rel},
             "validated_methods":vm,"validated_direct_edges":ve,"functions":fns,"slot8_dispatch_candidates":slots8(prior+traced)}
  prefix=a.output_prefix;prefix.parent.mkdir(parents=True,exist_ok=True);jp=prefix.with_suffix(".json");mp=prefix.with_suffix(".md")
  if jp.exists() or mp.exists():raise ValueError("refusing to overwrite existing report")
  jp.write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8")
  lines=["# A7 / A7 II PhaseAF helper and virtual-dispatch trace","","Read-only bounded Thumb traces from RTTI-validated methods and existing direct-call edges. Direct calls are recorded, not recursively followed unless explicitly seeded.","",
         "Tool SHA-256: "+r["tool"]["sha256"],"RTTI SHA-256: "+r["catalogue_sha256"],"Codeflow SHA-256: "+r["codeflow_sha256"],""]
  for m in ("a7","a7ii"):
   x=r[m];lines+=["## "+x["label"],"",f"Input verified: {x['input']['size']} bytes; SHA-256 {x['input']['sha256']}.",
                    f"Validated RTTI methods: {len(x['validated_methods'])}; validated direct-call edges: {len(x['validated_direct_edges'])}.",""]
   for f in x["functions"]:
    lines.append(f"- {f['entry']} ({f['key']}): {f['instruction_count']} instructions, {f['block_count']} blocks, {len(f['direct_calls'])} direct calls, {len(f['other_transfers'])} indirect/table transfers.")
    for c in f["direct_calls"]:lines.append("  - "+c["at"]+" -> "+str(c["target"]))
   lines+=["","Slot-8 virtual-dispatch candidates: "+json.dumps(x["slot8_dispatch_candidates"]),"","See JSON for disassembly and literal references.",""]
  lines += ["## Limits","","- Each CFG is bounded to 48 blocks, 420 instructions, and 0x20000 bytes from its root.",
            "- The virtual slot-8 caller scan covers only the prior seeded AF state functions and new explicit roots; absence does not exclude other callers.",
            "- Static traces do not prove runtime execution, object identity, algorithm semantics, or a measurable AF improvement.",
            "- No firmware bytes are changed; no backport or camera-side test is performed."]
  mp.write_text("\n".join(lines)+"\n",encoding="utf-8")
  print("Tool SHA-256:",r["tool"]["sha256"])
  for m in ("a7","a7ii"):
   x=r[m];print(x["label"],"roots",len(x["functions"]),"validated methods",len(x["validated_methods"]),"validated call edges",len(x["validated_direct_edges"]),"slot-8 candidates",len(x["slot8_dispatch_candidates"]))
   for f in x["functions"]:print(" ",f["entry"],f["key"],"insns",f["instruction_count"],"blocks",f["block_count"],"calls",len(f["direct_calls"]))
  print("JSON:",jp);print("Markdown:",mp);print("AV-CAM inputs read-only.")
  return 0
 except (OSError,ValueError,KeyError,TypeError,json.JSONDecodeError,struct.error) as e:
  print("ERROR:",e);return 2

if __name__=="__main__":raise SystemExit(main())
