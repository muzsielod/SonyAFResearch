#!/usr/bin/env python3
"""Read-only cross-reference scanner for local ARM ELF firmware files.

Reports symbol definitions/imports, dynamic relocations, direct BL/BLX callers,
common ARM PLT-to-GOT mappings, and candidate callback pointers in data sections.
It does not output disassembly or modify firmware files.
"""
from __future__ import annotations
import argparse, io, json, struct, sys
from pathlib import Path
from collections import defaultdict
from capstone import (Cs, CS_ARCH_ARM, CS_MODE_ARM, CS_MODE_THUMB,
                      CS_MODE_LITTLE_ENDIAN, CS_MODE_BIG_ENDIAN,
                      CS_OP_IMM, CS_OP_REG, CS_OP_MEM)
from elftools.elf.elffile import ELFFile
from elftools.elf.relocation import RelocationSection
from elftools.elf.sections import SymbolTableSection

PATTERNS = [
    "setPostEventFunc", "s_postEventFunc", "SDEventMap", "registerEventObserver",
    "registerEventId", "dispatchSystemEvent", "onSystemEventReceived",
    "CameraEventFocusStartParamCb", "CameraEventFocusDoneEventCb",
    "CameraEventFocusModeEventCb", "CameraEventAutoFocusModeEventCb",
    "CameraEventAutoFocusAreaParamCb", "CameraEventFocusParamCb",
    "CameraEventFocusAreaInfoEventCb", "CameraEventFocusStartParamList",
    "CameraEventFocusDoneEventList", "CameraEventFocusModeEventList",
    "CameraEventAutoFocusModeEventList", "CameraEventAutoFocusAreaParamList",
    "CameraEventFocusParamList", "isPhaseDetectAF", "getPhaseDetectSensorLensAdapter",
    "requestModelExecuteSetAfAreaModeFlex", "doSetTouchPointInRange",
    "handleFlexSwitchingPoints",
]
def match(name): return bool(name) and any(p.lower() in name.lower() for p in PATTERNS)
def norm(a): return int(a) & ~1

def symbols(elf):
    seen=set()
    for sec in elf.iter_sections():
        if isinstance(sec, SymbolTableSection):
            for s in sec.iter_symbols():
                k=(sec.name,s.name,int(s['st_value']),int(s['st_size']),s['st_info']['type'],str(s['st_shndx']))
                if k not in seen:
                    seen.add(k); yield sec.name,s

def relname(sec,elf,rel):
    st=elf.get_section(sec['sh_link']); i=int(rel['r_info_sym'])
    return st.get_symbol(i).name if isinstance(st,SymbolTableSection) and 0<i<st.num_symbols() else ''

def section_at(elf,addr,exec_only=False):
    for s in elf.iter_sections():
        a,z,fl=int(s['sh_addr']),int(s['sh_size']),int(s['sh_flags'])
        if a<=addr<a+z and (not exec_only or fl&4): return s
    return None

def plt_map(elf):
    got_syms={}
    for sec in elf.iter_sections():
        if isinstance(sec,RelocationSection) and '.plt' in sec.name:
            for r in sec.iter_relocations(): got_syms[int(r['r_offset'])]=relname(sec,elf,r)
    out={}; endian=CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    for sec in elf.iter_sections():
        if sec.name not in ('.plt','.plt.sec','.iplt') or int(sec['sh_size'])<12: continue
        md=Cs(CS_ARCH_ARM,CS_MODE_ARM|endian); md.detail=True
        ins=list(md.disasm(sec.data(),int(sec['sh_addr']))); by={i.address:i for i in ins}
        for a in ins:
            b,c=by.get(a.address+4),by.get(a.address+8)
            if not b or not c or (a.mnemonic,b.mnemonic,c.mnemonic)!=('add','add','ldr'): continue
            if len(a.operands)<3 or len(b.operands)<3 or len(c.operands)<2: continue
            x,y,z=a.operands[:3]; q,r,t=b.operands[:3]; u,v=c.operands[:2]
            if not (x.type==CS_OP_REG and y.type==CS_OP_REG and z.type==CS_OP_IMM and
                    q.type==CS_OP_REG and r.type==CS_OP_REG and t.type==CS_OP_IMM and
                    u.type==CS_OP_REG and v.type==CS_OP_MEM): continue
            if (a.reg_name(x.reg),a.reg_name(y.reg),b.reg_name(q.reg),b.reg_name(r.reg),c.reg_name(u.reg),c.reg_name(v.mem.base)) != ('ip','pc','ip','ip','pc','ip'): continue
            got=(a.address+8+int(z.imm)+int(t.imm)+int(v.mem.disp))&0xffffffff
            if got in got_syms and got_syms[got]: out[a.address]=(got,got_syms[got])
    return out

def scan_file(path,root,max_data):
    elf=ELFFile(io.BytesIO(path.read_bytes()))
    if elf.elfclass!=32 or elf['e_machine']!='EM_ARM': return None
    syms=list(symbols(elf)); targets=[]; funcs=[]; addr_names=defaultdict(list)
    for table,s in syms:
        name=s.name; val=int(s['st_value']); size=int(s['st_size']); ndx=s['st_shndx']
        defined=ndx not in ('SHN_UNDEF',0)
        secname=elf.get_section(ndx).name if defined and isinstance(ndx,int) and ndx<elf.num_sections() else ''
        if match(name):
            rec={'name':name,'table':table,'address':norm(val),'value':val,'size':size,'defined':defined,'section':secname}
            targets.append(rec)
            if defined: addr_names[norm(val)].append(name)
        if defined and s['st_info']['type']=='STT_FUNC' and size: funcs.append((name,val,size,table))
    relocs=[]
    for sec in elf.iter_sections():
        if isinstance(sec,RelocationSection):
            for r in sec.iter_relocations():
                n=relname(sec,elf,r)
                if match(n): relocs.append({'section':sec.name,'offset':int(r['r_offset']),'type':int(r['r_info_type']),'symbol':n})
    pmap=plt_map(elf); calls=[]; seen=set(); endian=CS_MODE_LITTLE_ENDIAN if elf.little_endian else CS_MODE_BIG_ENDIAN
    for name,val,size,table in funcs:
        start=norm(val); key=(start,size)
        if key in seen: continue
        seen.add(key); sec=section_at(elf,start,True)
        if sec is None: continue
        off=start-int(sec['sh_addr']); code=sec.data()[off:off+size]
        mode=(CS_MODE_THUMB if val&1 else CS_MODE_ARM)|endian
        md=Cs(CS_ARCH_ARM,mode); md.detail=True
        try:
            for ins in md.disasm(code,start):
                if not ins.mnemonic.startswith('bl') or not ins.operands or ins.operands[0].type!=CS_OP_IMM: continue
                dest=norm(ins.operands[0].imm); local=addr_names.get(dest,[]); imp=pmap.get(dest)
                if local or (imp and match(imp[1])):
                    calls.append({'caller':name,'caller_address':start,'callsite':ins.address,'target_address':dest,
                                  'target':'; '.join(local) if local else imp[1],'kind':'local' if local else 'PLT','got':imp[0] if imp else None})
        except Exception: pass
    # Non-executable allocated section scan for embedded function/data pointers.
    ptr={}
    for t in targets:
        if t['defined'] and t['value']:
            ptr.setdefault(t['value']&0xffffffff,[]).append(t['name'])
            ptr.setdefault((t['value']|1)&0xffffffff,[]).append(t['name'])
    datarefs=[]; fmt='<I' if elf.little_endian else '>I'
    if ptr:
        for sec in elf.iter_sections():
            fl=int(sec['sh_flags'])
            if sec['sh_type']!='SHT_PROGBITS' or not(fl&2) or fl&4: continue
            b=sec.data(); base=int(sec['sh_addr'])
            for off in range(0,max(0,len(b)-3),4):
                v=struct.unpack_from(fmt,b,off)[0]
                if v in ptr:
                    datarefs.append({'section':sec.name,'address':base+off,'value':v,'targets':sorted(set(ptr[v]))})
                    if len(datarefs)>=max_data: break
            if len(datarefs)>=max_data: break
    return {'file':str(path.relative_to(root)),'symbols':targets,'relocations':relocs,'calls':calls,'datarefs':datarefs,'plt_count':len(pmap)}

def main():
    ap=argparse.ArgumentParser(description='Read-only cross-reference scan of Sony ARM ELF firmware libraries')
    ap.add_argument('--root',required=True,help='Extracted firmware dev/ or partition root')
    ap.add_argument('--output',default='A7_AF_cross_library_xrefs.md')
    ap.add_argument('--json-output',default=None)
    ap.add_argument('--max-data-refs',type=int,default=100)
    args=ap.parse_args(); root=Path(args.root).expanduser().resolve()
    if not root.is_dir(): ap.error(f'Not a directory: {root}')
    paths=[]
    for p in root.rglob('*'):
        if p.is_file():
            try:
                with p.open('rb') as f:
                    if f.read(4)==b'\x7fELF': paths.append(p)
            except OSError: pass
    paths.sort(); records=[]
    for p in paths:
        try:
            r=scan_file(p,root,max(1,args.max_data_refs))
            if r and (r['symbols'] or r['relocations'] or r['calls'] or r['datarefs']): records.append(r)
        except Exception as e: records.append({'file':str(p.relative_to(root)),'error':f'{type(e).__name__}: {e}'})
    lines=['# Sony ILCE-7 static ELF cross-reference scan','',
           '> Read-only local analysis. This report contains symbol/reference metadata, not firmware bytes or disassembly.','',
           f'- Root: {root}',f'- ELF files scanned: **{len(paths)}**',f'- Files with relevant matches/errors: **{len(records)}**','']
    for pat in PATTERNS:
        defs=[]; imps=[]; refs=[]
        for r in records:
            for s in r.get('symbols',[]):
                if pat.lower() in s['name'].lower(): (defs if s['defined'] else imps).append((r['file'],s))
            for x in r.get('relocations',[]):
                if pat.lower() in x['symbol'].lower(): refs.append((r['file'],'reloc',x))
            for x in r.get('calls',[]):
                if pat.lower() in x['target'].lower(): refs.append((r['file'],'call',x))
            for x in r.get('datarefs',[]):
                if any(pat.lower() in n.lower() for n in x['targets']): refs.append((r['file'],'data',x))
        if not (defs or imps or refs): continue
        lines += [f'## {pat}','',f'- Definitions: {len(defs)}; imports: {len(imps)}; references: {len(refs)}']
        for file,s in defs[:30]: lines.append(f"- Definition: {file} {s['name']} at 0x{s['address']:08X}, size {s['size']}, {s['section'] or 'n/a'}")
        for file,s in imps[:30]: lines.append(f"- Import: {file} {s['name']}")
        for file,kind,x in refs[:100]:
            if kind=='call': lines.append(f"- Call: {file} {x['caller']} 0x{x['caller_address']:08X} -> {x['target']} 0x{x['target_address']:08X} at 0x{x['callsite']:08X} ({x['kind']}{', GOT 0x%08X'%x['got'] if x['got'] else ''})")
            elif kind=='reloc': lines.append(f"- Relocation: {file} {x['section']} 0x{x['offset']:08X} -> {x['symbol']} (type {x['type']})")
            else: lines.append(f"- Candidate pointer: {file} {x['section']} 0x{x['address']:08X} = 0x{x['value']:08X} -> {', '.join(x['targets'])}")
        lines.append('')
    lines += ['## Files','']
    for r in records:
        if 'error' in r: lines.append(f"- {r['file']} — scan error: {r['error']}")
        else: lines.append(f"- {r['file']} — symbols {len(r['symbols'])}, relocations {len(r['relocations'])}, calls {len(r['calls'])}, data-pointer candidates {len(r['datarefs'])}, mapped PLT entries {r['plt_count']}")
    lines += ['', '## Interpretation limits','',
      '- Imports and relocations prove a link-time reference, not runtime execution.',
      '- Direct BL/BLX matches are static callsites, not proof of runtime reachability.',
      '- Data-pointer matches are heuristic and require validation in context.',
      '- Indirect calls, dynamic symbol lookup, stripped code, and unlabelled routines may be missed.',
      '- No static match does not prove that a callback is never installed.','']
    out=Path(args.output).expanduser().resolve(); out.parent.mkdir(parents=True,exist_ok=True); out.write_text('\n'.join(lines),encoding='utf-8')
    if args.json_output:
        jp=Path(args.json_output).expanduser().resolve(); jp.parent.mkdir(parents=True,exist_ok=True); jp.write_text(json.dumps({'root':str(root),'elf_count':len(paths),'files':records},indent=2),encoding='utf-8')
    print(f'ARM ELF files scanned: {len(paths)}')
    print(f'Report: {out} ({out.stat().st_size:,} bytes)')
    if args.json_output: print(f'JSON: {jp} ({jp.stat().st_size:,} bytes)')
    print('Firmware inputs were not modified.')
    return 0
if __name__=='__main__': raise SystemExit(main())
