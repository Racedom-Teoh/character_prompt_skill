# Z-Image Turbo text-to-image. usage: python zt2i.py prompt.txt <prefix> [N=3] [W=1280] [H=704]
import sys,random,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import comfy
p=open(sys.argv[1],encoding="utf-8").read().strip(); prefix=sys.argv[2]
n=int(sys.argv[3]) if len(sys.argv)>3 else 3; W=int(sys.argv[4]) if len(sys.argv)>4 else 1280; H=int(sys.argv[5]) if len(sys.argv)>5 else 704
ids=[]
for i in range(n):
    g={"1":{"class_type":"UNETLoader","inputs":{"unet_name":"z_image_turbo_bf16.safetensors","weight_dtype":"default"}},
       "2":{"class_type":"CLIPLoader","inputs":{"clip_name":"qwen_3_4b.safetensors","type":"qwen_image","device":"default"}},
       "3":{"class_type":"VAELoader","inputs":{"vae_name":"ae.safetensors"}},
       "7":{"class_type":"EmptySD3LatentImage","inputs":{"width":W,"height":H,"batch_size":1}},
       "5":{"class_type":"CLIPTextEncode","inputs":{"clip":["2",0],"text":p}},
       "6":{"class_type":"ConditioningZeroOut","inputs":{"conditioning":["5",0]}},
       "4":{"class_type":"KSampler","inputs":{"model":["1",0],"positive":["5",0],"negative":["6",0],"latent_image":["7",0],"seed":random.randint(1,2**48),"steps":8,"cfg":1,"sampler_name":"euler","scheduler":"simple","denoise":1.0}},
       "8":{"class_type":"VAEDecode","inputs":{"samples":["4",0],"vae":["3",0]}},
       "20":{"class_type":"SaveImage","inputs":{"images":["8",0],"filename_prefix":f"{prefix}_{i+1}"}}}
    ids.append(comfy.queue(g))
for fs in comfy.wait(ids).values(): print(*fs,sep="\n")
