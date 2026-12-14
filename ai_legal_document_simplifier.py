"""AI Legal Document Simplifier - plain-English rewrite + summary (demo, not legal advice)."""
import re
GLOSSARY={"hereinafter":"from now on","notwithstanding":"despite","pursuant to":"under","in the event that":"if","prior to":"before","subsequent to":"after","the party of the first part":"the first person/company","indemnify":"protect against loss","terminate":"end","commence":"start","obligation":"duty","liability":"responsibility for loss","whereas":"because","aforementioned":"mentioned above","in accordance with":"following","shall":"must","utilize":"use","remuneration":"pay","breach":"breaking of the agreement"}
SAMPLE=("This agreement shall commence prior to 1 April. Notwithstanding any other clause, "
 "the party of the first part shall indemnify the other party pursuant to this agreement. "
 "In the event that either side wishes to terminate, notice must be given subsequent to a breach. "
 "Remuneration shall be paid in accordance with the aforementioned schedule.")
def simplify(text):
    out=text; swaps=[]
    for hard,easy in sorted(GLOSSARY.items(),key=lambda x:-len(x[0])):
        pat=re.compile(r"\b"+re.escape(hard)+r"\b",re.I)
        if pat.search(out): swaps.append((hard,easy)); out=pat.sub(easy,out)
    return out,swaps
def key_points(text):
    sents=[s.strip() for s in re.split(r"(?<=[.!?])\s+",text) if s.strip()]
    scored=[]
    for s in sents:
        score=sum(k in s.lower() for k in ["must","pay","end","start","notice","responsibility","duty"])
        scored.append((score,s))
    return [s for _,s in sorted(scored,reverse=True)[:3]]
def main():
    print("=== AI Legal Document Simplifier (demo, not legal advice) ===")
    print("\nORIGINAL:\n",SAMPLE)
    simple,swaps=simplify(SAMPLE)
    print("\nPLAIN ENGLISH:\n",simple)
    print("\nSwaps made:",", ".join(f"{a}->{b}" for a,b in swaps))
    print("\nKey points:")
    for p in key_points(simple): print("  -",p)
    print(f"\nReadability: {len(SAMPLE.split())} words, {len(swaps)} hard phrases simplified.")
if __name__=="__main__": main()
