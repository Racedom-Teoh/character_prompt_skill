# pi-H3 I2VA (or FL2VA with env LAST=last_frame.png). usage: python i2va.py prompt.txt first_frame.png <seconds> <prefix> [N_seeds=2]
import sys,random,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import comfy
pf,img,sec,prefix=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]; n=int(sys.argv[5]) if len(sys.argv)>5 else 2
L=max(4,round(sec*24/4)*4)   # 24 fps, length multiple of 4 (3 s -> 72)
p=open(pf,encoding="utf-8").read().strip().replace("\r\n","\n").replace("\n","\r\n")
name=comfy.upload(img); last=comfy.upload(os.environ["LAST"]) if os.environ.get("LAST") else None; ids=[]
for i in range(n):
    g=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"pih3_api.json"),encoding="utf-8-sig"))
    g["8"]["inputs"]["prompt"]="【文本1】\r\n图片1\r\n\r\n【文本1】\r\n"+p
    g["8"]["inputs"].update(length=L,width=1280,height=704)
    g["9001"]["inputs"]["image"]=name
    if last: g["9002"]={"class_type":"LoadImage","inputs":{"image":last}}; g["8"]["inputs"]["last_frame"]=["9002",0]
    g["11"]["inputs"]["noise_seed"]=random.randint(1,2**31)
    g["17"]["inputs"]["filename_prefix"]=f"{prefix}_{i+1}"
    ids.append(comfy.queue(g))
for fs in comfy.wait(ids,3600).values(): print(*fs,sep="\n")
