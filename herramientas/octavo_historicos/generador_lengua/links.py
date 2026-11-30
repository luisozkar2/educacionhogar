import fitz, json, sys, re
doc = fitz.open(sys.argv[1])
out = []
for p in doc:
    for l in p.get_links():
        if l.get("uri"):
            txt = p.get_textbox(l["from"] + (-2, -1, 2, 1)).replace("\n", " ").strip()
            out.append({"pag": p.number + 1, "y": round(l["from"].y0), "uri": l["uri"], "texto": txt})
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), "enlaces")
