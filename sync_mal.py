import json,os,urllib.request
url="https://api.myanimelist.net/v2/users/NighTSkyOnMAL/animelist?fields=list_status&limit=1000&nsfw=false&sort=list_updated_at"
out=[]
while url:
    r=urllib.request.Request(url,headers={"X-MAL-CLIENT-ID":os.environ["MAL_CLIENT_ID"]})
    j=json.load(urllib.request.urlopen(r))
    for d in j["data"]:
        n,s=d["node"],d["list_status"]
        out.append(dict(id=n["id"],title=n["title"],img=n.get("main_picture",{}).get("medium",""),status=s["status"],score=s["score"],seen=s["num_episodes_watched"]))
    url=j.get("paging",{}).get("next")
json.dump(out,open("mal.json","w"),ensure_ascii=False)
