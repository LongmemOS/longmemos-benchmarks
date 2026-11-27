"""Offline verifier. Run with Python 3.10+ in any directory. Uses no other packages."""
import hashlib
import json
import math
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path

FORMATS = {"longmemeval":{"S":500,"M":500},"locomo":{"all":1986},"beam":{"1M":700,"10M":200},
           "personamem-v2":{"128k":5000},"memoryagentbench":{"full":2071}}
ROW_KEYS = {"item_id","split","category","prediction","judge_score","judge_verdict","judge_model"}
CATEGORIES={"longmemeval":{"type","abstention"},"locomo":{"type","tier"},"beam":{"type"},
    "personamem-v2":{"preference","scenario","subject","updated","sensitive","distance","distance_bin","topic"},
    "memoryagentbench":{"dimension","source"}}
DOCS = ("RUN_LOCK.sanitized.json","FINAL_REPORT.sanitized.json","predictions_and_judgments.sanitized.jsonl")
CHUNK = 4*1024*1024
MAB_LAYOUT = {
    "AR": {"longmemeval_s*":300, "eventqa_full":500, "ruler_qa1_197K":100, "ruler_qa2_421K":100},
    "TTL": {"icl_banking77_5900shot_balance":100, "icl_clinic150_7050shot_balance":100,
            "icl_nlu_8296shot_balance":100, "icl_trec_coarse_6600shot_balance":100,
            "icl_trec_fine_6400shot_balance":100, "recsys_redial_full":200},
    "LRU": {"detective_qa":71, "infbench_sum_eng_shots2":100},
    "CR-SH": {"factconsolidation_sh_262k":100}, "CR-MH": {"factconsolidation_mh_262k":100},
}
REDIAL = "recsys_redial_full"
MAB_PUBLIC_KEYS = {"item_id","competency","sub_source","prediction","judge_score","judge_verdict","judge_model"}

def unit_ratio(value):
    value = Fraction(value)
    pct = Decimal(value.numerator) * 100 / Decimal(value.denominator)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator),
            "pct": float(pct.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)), "pct_8dp": format(pct, ".8f")}

def mean_of(values):
    values = list(values)
    return sum(values, Fraction()) / len(values)

def common_mab_row(item):
    expected = MAB_PUBLIC_KEYS | ({"judge_recall_at_5"} if item["sub_source"] == REDIAL else set())
    if set(item) != expected or item["sub_source"] not in MAB_LAYOUT.get(item["competency"], {}):
        raise ValueError("unexpected MemoryAgentBench row")
    return {**{k:item[k] for k in MAB_PUBLIC_KEYS - {"competency","sub_source"}},
            "split":"full", "category":{"dimension":item["competency"], "source":item["sub_source"]}}

def mab_measures(items):
    cells = {src:[0,Fraction(),0] for group in MAB_LAYOUT.values() for src in group}
    r5 = Fraction()
    for item in items:
        source = item["sub_source"]
        common_mab_row(item)
        credit = Fraction(str(item["judge_score"]))
        verdict = item["judge_verdict"]
        if not 0 <= credit <= 1 or type(verdict) is not bool or verdict != (credit >= Fraction(1,2)):
            raise ValueError("invalid MAB credit")
        cell = cells[source]
        cell[0] += 1
        cell[1] += credit
        cell[2] += int(verdict)
        if source == REDIAL:
            alternate = Fraction(str(item["judge_recall_at_5"]))
            if not 0 <= alternate <= credit:
                raise ValueError("invalid recommendation recall")
            r5 += alternate
    for sources in MAB_LAYOUT.values():
        if any(cells[src][0] != n for src,n in sources.items()):
            raise ValueError("unexpected canonical source census")
    source_means = {s:v[1]/v[0] for s,v in cells.items()}
    totals = {d:sum(cells[s][1] for s in sources)/sum(sources.values()) for d,sources in MAB_LAYOUT.items()}
    equal = {d:mean_of(source_means[s] for s in sources) for d,sources in MAB_LAYOUT.items()}
    cr = mean_of([equal["CR-SH"],equal["CR-MH"]])
    icl = mean_of(source_means[s] for s in MAB_LAYOUT["TTL"] if s != REDIAL)
    ttl = mean_of([icl,source_means[REDIAL]])
    r5_mean = r5 / cells[REDIAL][0]
    ttl5 = mean_of([icl,r5_mean])
    total = sum(v[0] for v in cells.values())
    passed = sum(v[2] for v in cells.values())
    def macro(ar,learning,lru):return mean_of([ar,learning,lru,cr])
    def measure(value,formula):return {**unit_ratio(value),"formula":formula}
    exact_total = sum(c[1] for c in cells.values())
    return {
        "population":total, "passed":passed, "pass_at_half":unit_ratio(Fraction(passed,total)),
        "sum_of_item_credit":str(exact_total),
        "five_conventions":{
            "micro":measure(exact_total/total,"sum of native per-item credit / 2071"),
            "four_item_pooled":measure(macro(totals["AR"],totals["TTL"],totals["LRU"]),
                                      "(AR pooled + TTL pooled + LRU pooled + (CR-SH + CR-MH)/2)/4"),
            "four_paper_groups":measure(macro(equal["AR"],ttl,equal["LRU"]),
                                       "(mean(4 AR sources) + (mean(5 ICL) + ReDial@10)/2 + mean(2 LRU sources) + mean(2 CR sources))/4"),
            "four_equal_sources":measure(macro(equal["AR"],equal["TTL"],equal["LRU"]),
                                        "(mean(4 AR) + mean(6 TTL) + mean(2 LRU) + mean(2 CR))/4"),
            "five_split_cr":measure(mean_of(totals.values()),"(AR pooled + TTL pooled + LRU pooled + CR-SH + CR-MH)/5; CR accounts for 40%"),
        },
        "by_source":{s:{"n":v[0],"passed":v[2],"credit_sum":str(v[1]),"mean":unit_ratio(source_means[s])}
                     for s,v in cells.items()},
        "paper_group_components":{k:unit_ratio(v) for k,v in {"AR":equal["AR"],"ICL5":icl,"ReDial@10":source_means[REDIAL],
                                    "TTL":ttl,"LRU":equal["LRU"],"CR":cr}.items()},
        "recommendation_cutoff_sensitivity":{"ReDial@5":unit_ratio(r5_mean),"TTL_with_ReDial@5":unit_ratio(ttl5),
            "four_paper_groups_with_ReDial@5":unit_ratio(macro(equal["AR"],ttl5,equal["LRU"])),
            "scope":"Only the recommendation cutoff changes. The original judgments and other task metrics are held fixed."},
    }
def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        while part:=f.read(CHUNK): h.update(part)
    return h.hexdigest()
def records(path):
    with path.open("rb") as f:
        tail=b""
        while part:=f.read(CHUNK):
            data=tail+part
            a=data.split(b"\n")
            tail=a.pop()
            if len(tail)>8*1024*1024: raise ValueError("oversize record")
            for line in a: yield json.loads(line)
        if tail: yield json.loads(tail)
def fmt(value,n=6):
    return float(Decimal(str(value)).quantize(Decimal(1).scaleb(-n),rounding=ROUND_HALF_UP))
def rollup(rows):
    groups={}
    ids={}
    seen=set()
    for r in rows:
        if set(r)!=ROW_KEYS or not all(isinstance(r[k],str) for k in ("item_id","split","judge_model","prediction")):
            raise ValueError("unexpected row structure")
        identity=(r["split"],r["item_id"])
        if identity in seen or not identity[1]: raise ValueError("missing or duplicate identity")
        seen.add(identity)
        ids.setdefault(identity[0],[]).append(identity[1])
        m=r["judge_score"]
        if type(m) not in (int,float) or not math.isfinite(m) or not 0<=m<=1: raise ValueError("invalid mark")
        val=Decimal(str(m))
        if type(r["judge_verdict"]) is not bool or r["judge_verdict"]!=(val>=Decimal("0.5")): raise ValueError("inconsistent verdict")
        c=r["category"]
        if not isinstance(c,dict) or not c or not all(isinstance(k,str) and isinstance(v,str) for k,v in c.items()):
            raise ValueError("invalid category")
        slice_keys=[("all",),("split",r["split"])]
        for k,v in c.items():
            slice_keys.extend([("category",k,v),("split-category",r["split"],k,v)])
        for key in slice_keys:
            cell=groups.setdefault(key,[0,Decimal(0),0,0])
            cell[0]+=1;cell[1]+=val;cell[2]+=int(r["judge_verdict"]);cell[3]+=int(val==1)
    stats=[]
    for key,(n,total,p,e) in sorted(groups.items()):
        stats.append({"group":list(key),"n":n,"sum":float(total),"mean":fmt(total/n),
                      "mean_pct":fmt(100*total/n,2),"passed":p,"pass_pct":fmt(Decimal(100)*p/n,2),"exact":e})
    identity_hashes={k:hashlib.sha256(("\n".join(sorted(v))+"\n").encode()).hexdigest() for k,v in ids.items()}
    return stats,identity_hashes
def primary_measures(name,stats):
    cells={tuple(x["group"]):x for x in stats}
    def percent(key,col):return cells[key][col]
    if name=="longmemeval":return {s+"_accuracy_pct":percent(("split",s),"pass_pct") for s in ("S","M")}
    if name=="locomo":return {"four_category_accuracy_pct":percent(("category","tier","1–4"),"pass_pct"),"five_category_accuracy_pct":percent(("all",),"pass_pct")}
    if name=="beam":return {"overall_pass_pct":percent(("all",),"pass_pct"),"1M_pass_pct":percent(("split","1M"),"pass_pct"),
        "10M_pass_pct":percent(("split","10M"),"pass_pct"),"10M_rubric_mean_pct":percent(("split","10M"),"mean_pct")}
    result={"overall_mean_pct":percent(("all",),"mean_pct"),"overall_pass_pct":percent(("all",),"pass_pct")}
    if name=="memoryagentbench":
        dims=("AR","TTL","LRU","CR-SH","CR-MH")
        for field in ("mean_pct","pass_pct"):
            result["five_dimension_macro_"+field]=fmt(sum(Decimal(str(percent(("category","dimension",d),field))) for d in dims)/5,2)
    return result

def verify(root, *, allow_pending=False):
    root=Path(root).resolve(strict=True)
    listings={}
    for line in (root/"SHA256SUMS.txt").read_text("utf-8").splitlines():
        hx,sep,name=line.partition("  ")
        if not sep or not re.fullmatch("[0-9a-f]{64}",hx) or name in listings:
            raise ValueError("invalid manifest")
        listings[name]=hx
    actual=set()
    for p in root.rglob("*"):
        if p.is_symlink(): raise ValueError("link in archive")
        if p.is_file(): actual.add(p.relative_to(root).as_posix())
    if actual!=set(listings)|{"SHA256SUMS.txt"}:raise ValueError("unexpected or missing file")
    for name,val in listings.items():
        if sha(root/name)!=val:raise ValueError("digest mismatch: "+name)
    expected={".gitattributes","README.md","verify_public_kit.py","SHA256SUMS.txt"}
    if (root/".gitattributes").read_bytes()!=b"* -text\n":raise ValueError("missing byte-preserving checkout convention")
    count=0
    for name,expected_counts in FORMATS.items():
        folder=root/name
        if name=="memoryagentbench" and (folder/"PENDING.txt").exists():
            if not allow_pending:raise ValueError("incomplete five-family edition")
            expected.add(name+"/PENDING.txt")
            continue
        expected.update(name+"/"+file for file in DOCS)
        lock=json.loads((folder/DOCS[0]).read_bytes())
        result=json.loads((folder/DOCS[1]).read_bytes())
        if set(lock)!={"benchmark","version","dataset_fingerprints","frozen_binary_sha256","answer_model","judge_model","rules","identity_commitments"}:
            raise ValueError("unexpected run description")
        if lock["benchmark"]!=name or lock["frozen_binary_sha256"]!="6fe5dc92554adaad94128f44d566c826a95f0dedc332d929e6d3e09f3ab6baba":
            raise ValueError("bad run description")
        if not lock["dataset_fingerprints"] or not all(re.fullmatch("[0-9a-f]{64}",v) for v in lock["dataset_fingerprints"].values()):
            raise ValueError("bad dataset reference")
        def checked_rows():
            for item in records(folder/DOCS[2]):
                if name=="memoryagentbench":
                    item=common_mab_row(item)
                if set(item["category"])!=CATEGORIES[name]:raise ValueError("unexpected category structure: "+name)
                if item["judge_model"] not in (lock["judge_model"],"deterministic"):raise ValueError("judge identity mismatch")
                yield item
        stats,ids=rollup(checked_rows())
        rebuilt={"benchmark":name,"aggregates":stats,"primary_measures":primary_measures(name,stats)}
        if name=="memoryagentbench":
            rebuilt["canonical_conventions"]=mab_measures(records(folder/DOCS[2]))
        if ids!=lock["identity_commitments"] or result!=rebuilt:
            raise ValueError("recalculation mismatch: "+name)
        totals={c["group"][1]:c["n"] for c in stats if c["group"][0]=="split"}
        if totals!=expected_counts:raise ValueError("unexpected population: "+name)
        count+=sum(totals.values())
    if actual!=expected:raise ValueError("unexpected archive structure")
    return count
if __name__=="__main__":
    try:
        root=Path(__file__).resolve().parent
        print("Verified",verify(root),"records and all package digests.")
        for name in FORMATS:
            path=root/name/DOCS[1]
            if not path.is_file():continue
            result=json.loads(path.read_bytes())
            if name=="memoryagentbench":
                for method,value in result["canonical_conventions"]["five_conventions"].items():
                    print(name,method, str(value["pct_8dp"])+"%")
            for v in result["aggregates"]:
                g=v["group"]
                if g[0]=="split" or (name=="beam" and g==["all"]) or (name=="locomo" and g[:2]==["category","tier"]) or (name=="memoryagentbench" and g[:2]==["category","dimension"]):
                    print(name,"/".join(g),f'{v["passed"]}/{v["n"]}',f'pass {v["pass_pct"]:.2f}%',f'mean {v["mean_pct"]:.2f}%')
    except (OSError,KeyError,ValueError,TypeError) as e:
        sys.exit("Verification failed: "+str(e))
