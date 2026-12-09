import json,os,sys,time,urllib.request,uuid
sys.stdout.reconfigure(encoding="utf-8")
URL=os.environ.get("COMFY_URL","http://127.0.0.1:8188")
OUT=os.environ.get("COMFY_OUTPUT","ComfyUI/output")  # set to your ComfyUI output folder
def upload(path):
    b="----x"+uuid.uuid4().hex; name="lps_"+uuid.uuid4().hex[:6]+"_"+os.path.basename(path)
    data=(f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{name}\"\r\nContent-Type: image/png\r\n\r\n").encode()+open(path,"rb").read()+f"\r\n--{b}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n--{b}--\r\n".encode()
    return json.load(urllib.request.urlopen(urllib.request.Request(URL+"/upload/image",data,{"Content-Type":"multipart/form-data; boundary="+b})))["name"]
def queue(g):
    r=json.load(urllib.request.urlopen(urllib.request.Request(URL+"/prompt",json.dumps({"prompt":g}).encode(),{"Content-Type":"application/json"})))
    if r.get("node_errors"): raise SystemExit(f"node_errors: {r['node_errors']}")
    return r["prompt_id"]
def wait(ids,timeout=1800):
    files={}; t=time.time()
    while ids and time.time()-t<timeout:
        for pid in list(ids):
            h=json.load(urllib.request.urlopen(f"{URL}/history/{pid}")).get(pid)
            if not h: continue
            st=h.get("status",{})
            if st.get("status_str")=="error": raise SystemExit(f"{pid} failed: {st.get('messages',[])[-1:]}")
            fs=[]
            for o in h.get("outputs",{}).values():
                for k in ("images","gifs","videos"):
                    for f in o.get(k,[]): fs.append(os.path.join(OUT,f.get("subfolder",""),f["filename"]).replace("\\","/"))
            if st.get("completed") or fs: files[pid]=fs; ids.remove(pid)
        time.sleep(3)
    return files
