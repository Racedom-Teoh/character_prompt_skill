import json,sys,random,urllib.request,uuid,os
def upload(path):
    b="----x"+uuid.uuid4().hex; name=os.path.basename(path)
    data=(f"--{b}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{name}\"\r\nContent-Type: image/png\r\n\r\n").encode()+open(path,"rb").read()+f"\r\n--{b}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue\r\n--{b}--\r\n".encode()
    r=urllib.request.urlopen(urllib.request.Request(os.environ.get("COMFY_URL","http://127.0.0.1:8188")+"/upload/image",data,{"Content-Type":"multipart/form-data; boundary="+b}))
    return json.load(r)["name"]
jobs=json.load(open(sys.argv[1],encoding="utf-8")); prefix=sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 1
W,H=int(os.environ.get("W",1280)),int(os.environ.get("H",720))
for name,j in jobs.items():
    i1=upload(j["img1"]); i2=upload(j["img2"])
    for s in range(n):
        g={
         "1":{"class_type":"UNETLoader","inputs":{"unet_name":"qwen_image_edit_2511_fp8mixed.safetensors","weight_dtype":"default"}},
         "2":{"class_type":"LoraLoaderModelOnly","inputs":{"model":["1",0],"lora_name":"Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors","strength_model":1.0}},
         "3":{"class_type":"ModelSamplingAuraFlow","inputs":{"model":["2",0],"shift":3.1}},
         "4":{"class_type":"CLIPLoader","inputs":{"clip_name":"qwen_2.5_vl_7b_fp8_scaled.safetensors","type":"qwen_image","device":"default"}},
         "5":{"class_type":"VAELoader","inputs":{"vae_name":"qwen_image_vae.safetensors"}},
         "6":{"class_type":"LoadImage","inputs":{"image":i1}},
         "7":{"class_type":"LoadImage","inputs":{"image":i2}},
         "8":{"class_type":"ImageScale","inputs":{"image":["6",0],"upscale_method":"lanczos","width":W,"height":H,"crop":"center"}},
         "9":{"class_type":"TextEncodeQwenImageEditPlus","inputs":{"clip":["4",0],"prompt":j["prompt"],"vae":["5",0],"image1":["8",0],"image2":["7",0]}},
         "10":{"class_type":"TextEncodeQwenImageEditPlus","inputs":{"clip":["4",0],"prompt":"","vae":["5",0],"image1":["8",0],"image2":["7",0]}},
         "11":{"class_type":"VAEEncode","inputs":{"pixels":["8",0],"vae":["5",0]}},
         "12":{"class_type":"KSampler","inputs":{"model":["3",0],"positive":["9",0],"negative":["10",0],"latent_image":["11",0],"seed":random.randint(1,2**48),
               "steps":4,"cfg":1.0,"sampler_name":"euler","scheduler":"simple","denoise":1.0}},
         "13":{"class_type":"VAEDecode","inputs":{"samples":["12",0],"vae":["5",0]}},
         "14":{"class_type":"SaveImage","inputs":{"images":["13",0],"filename_prefix":f"{prefix}/{name}_{s}"}}}
        r=urllib.request.urlopen(urllib.request.Request(os.environ.get("COMFY_URL","http://127.0.0.1:8188")+"/prompt",json.dumps({"prompt":g}).encode(),{"Content-Type":"application/json"}))
        print(name,s,json.load(r)["prompt_id"])
