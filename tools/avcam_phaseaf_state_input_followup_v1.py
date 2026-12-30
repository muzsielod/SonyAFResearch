#!/usr/bin/env python3
"""Read-only bounded Thumb trace of PhaseAF state-input dependencies."""
import argparse, hashlib, json, struct
from collections import deque
from pathlib import Path

SIZE=12127544
DIGEST="412658c5c3affe7bb6fe0e0002dee0724fb47237917c729f9051eccac26153a4"
BASE=0x43541000
ROOTS=[("state_input_probe_1C90C0",0x1C90C0),("state_mode_branch_5E3334",0x5E3334),("state_mode_branch_3E65FC",0x3E65FC)]
CELL=0xB900B8

def u32(b,o):
    return struct.unpack_from("<I",b,o)[0] if 0<=o<=len(b)-4 else None
def sha(b): return hashlib.sha256(b).hexdigest()
def offset(v,n):
    if BASE<=v<BASE+n: return v-BASE,"linked_address"
    if 0<=v<n: return v,"raw_offset_candidate"
    return None,"outside_image"
def window(b,c,before=64,after=96):
    s=max(0,c-before); e=min(len(b),c+after); x=b[s:e]
    return {"start":hex(s),"end_exclusive":hex(e),"length":len(x),"bytes_hex":x.hex(),
            "words_le":[{"offset":hex(s+i),"value":hex(u32(x,i))} for i in range(0,len(x)-3,4)]}
def conditional(m):
    return m.split(".")[0] in {"cbz","cbnz","beq","bne","bcs","bcc","bmi","bpl","bvs","bvc","bhi","bls","bge","blt","bgt","ble","bhs","blo"}
def trace(md,b,start):
    from capstone.arm_const import ARM_OP_IMM,ARM_OP_MEM,ARM_REG_PC
    q=deque([start]); queued={start}; seen=set(); blocks=[]; calls=[]; literals=[]
    while q and len(blocks)<40 and len(seen)<360:
        bs=q.popleft(); pc=bs; rows=[]
        while 0<=pc<len(b)-1 and abs(pc-start)<=0x18000 and len(seen)<360 and pc not in seen:
            ins=next(iter(md.disasm(b[pc:pc+4],pc,count=1)),None)
            if ins is None: break
            seen.add(pc); m=ins.mnemonic.lower()
            rows.append({"address":hex(pc),"mnemonic":m,"op_str":ins.op_str,"size":ins.size})
            if m.startswith("ldr") and len(ins.operands)>1 and ins.operands[1].type==ARM_OP_MEM and ins.operands[1].mem.base==ARM_REG_PC:
                cell=((pc+4)&~3)+int(ins.operands[1].mem.disp)
                literals.append({"at":hex(pc),"cell":hex(cell),"value":hex(u32(b,cell)) if u32(b,cell)!=None else None})
            nxt=pc+ins.size
            if m in ("bl","blx"):
                imm=next((int(x.imm) for x in ins.operands if x.type==ARM_OP_IMM),None)
                calls.append({"at":hex(pc),"target":hex(imm&~1) if imm is not None else None,"kind":"direct" if imm is not None else "indirect"})
                pc=nxt; continue
            if (m=="bx" and ins.op_str.strip().lower()=="lr") or (m.startswith("pop") and "pc" in ins.op_str.lower()): break
            if conditional(m) or m.split(".")[0]=="b":
                imm=next((int(x.imm) for x in ins.operands if x.type==ARM_OP_IMM),None)
                if imm is not None:
                    t=imm&~1
                    if 0<=t<len(b) and abs(t-start)<=0x18000 and t not in queued: q.append(t); queued.add(t)
                if conditional(m): pc=nxt; continue
                break
            if m in ("tbb","tbh"): break
            pc=nxt
        blocks.append({"start":hex(bs),"instructions":rows})
    return {"entry":hex(start),"block_count":len(blocks),"instruction_count":len(seen),"truncated":bool(q),"blocks":blocks,"calls":calls,"literals":literals}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--a7ii",type=Path,required=True); p.add_argument("--previous-report",type=Path,required=True); p.add_argument("--output-prefix",type=Path,required=True)
    a=p.parse_args()
    from capstone import Cs,CS_ARCH_ARM,CS_MODE_THUMB,__version__
    b=a.a7ii.read_bytes()
    if len(b)!=SIZE or sha(b)!=DIGEST: raise SystemExit("A7 II AV-CAM identity mismatch")
    prev=json.loads(a.previous_report.read_text(encoding="utf-8-sig"))
    assert prev["input"]["verified"] and prev["input"]["sha256"]==DIGEST
    assert prev["s1_byte_store_target"]["source_cell"]=="0xb900b8" and prev["s1_byte_store_target"]["value"]=="0x4403575b"
    md=Cs(CS_ARCH_ARM,CS_MODE_THUMB); md.detail=True
    funcs=[]
    for name,addr in ROOTS:
        f=trace(md,b,addr); f["name"]=name; funcs.append(f)
    value=u32(b,CELL); off,kind=offset(value,len(b))
    result={"schema_version":1,"tool":{"name":Path(__file__).name,"version":"1.0.0","sha256":sha(Path(__file__).read_bytes()),"capstone":__version__},
      "input":{"size":len(b),"sha256":DIGEST,"verified":True},"previous_report_sha256":sha(a.previous_report.read_bytes()),
      "scope":"Bounded Thumb CFGs from explicit prior-report call targets; static byte-target inspection; no whole-image scan.",
      "functions":funcs,"s1_byte_store_target":{"source_cell":hex(CELL),"value":hex(value),"mapped_file_offset":hex(off) if off is not None else None,
      "value_kind":kind,"low_bit_set":bool(value&1),"window":window(b,off) if off is not None else None,"consumer":"0x230D26 STRB r1,[r3]"},
      "limits":["Static image contents may differ from runtime-initialized memory.","CFGs are bounded to 40 blocks, 360 instructions, and 0x18000 bytes per root.",
      "Roots are explicit targets from the previous report; this is not a full call graph.","The odd byte-store address is not classified as a code pointer solely from its low bit.",
      "No firmware bytes are changed; no camera is accessed, flashed, or tested."]}
    pref=a.output_prefix; pref.parent.mkdir(parents=True,exist_ok=True); jp=pref.with_suffix(".json"); mp=pref.with_suffix(".md")
    if jp.exists() or mp.exists(): raise SystemExit("Refusing to overwrite existing report")
    jp.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    lines=["# PhaseAF state-input and S1 byte-target follow-up","",f"Tool SHA-256: `{result['tool']['sha256']}`",f"A7 II AV-CAM SHA-256: `{DIGEST}`","","## Bounded traces",""]
    for f in funcs:
        lines += [f"### `{f['entry']}` — {f['name']}",f"{f['instruction_count']} instructions; {f['block_count']} blocks; truncated={f['truncated']}.",
          "Calls: "+(", ".join(f"`{x['at']} -> {x['target'] or 'indirect'}`" for x in f["calls"]) or "none"),""]
        for bl in f["blocks"]:
            for x in bl["instructions"]: lines.append(f"- `{x['address']}` `{x['mnemonic']} {x['op_str']}`")
        lines.append("")
    lines += ["## S1 byte-store destination","",f"Cell `{hex(CELL)}` contains `{hex(value)}`, mapped to `{hex(off) if off is not None else 'unmapped'}`; low bit set={bool(value&1)}.",
      "This address is used by `STRB r1,[r3]` at `0x230D26`; the window is data, not code.","","## Limits",""]+["- "+x for x in result["limits"]]
    mp.write_text("\n".join(lines)+"\n",encoding="utf-8")
    print("Tool SHA-256:",result["tool"]["sha256"]); print("Verified A7 II AV-CAM:",len(b),DIGEST)
    for f in funcs: print(f["entry"],f["name"],"instructions",f["instruction_count"],"blocks",f["block_count"],"calls",len(f["calls"]))
    print("S1 byte target:",hex(value),"mapped",hex(off) if off is not None else None,"low bit",bool(value&1))
    print("JSON:",jp); print("Markdown:",mp); print("Firmware inputs read-only.")
if __name__=="__main__": main()
