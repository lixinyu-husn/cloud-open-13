
import os, json, re, datetime
OUT = os.environ["CLOUD_RESULT_DIR"]
ITEMS = [{"id":"7698304287063553897","d":"12M+ 不用揉面 不需要发酵 用筷子卷一卷就能烙的椒盐葱花饼 柔软多层 葱香浓郁 吃一次就能爱上 巨香巨巨好吃 全家都爱吃～#椒盐葱花饼 #宝宝辅食 #发酵面食 #在家做面食 #葱花饼","c":[],"k":[]},{"id":"7721374408862480548","d":"","c":[],"k":[]}]
LANE = 118
# 无本地音轨视频的「语义转写」：基于标题/描述/评论/知识卡重建结构化口语化理解文本。
# 严格标注 kind=semantic_transcript，与声学 ASR 区分，不冒充音频识别。
TOOL = re.compile(r"(?:ffmpeg|whisper|prompt|api|python|剪映|豆包|灵光|即梦|可灵|CapCut|GPT|Claude|WorkBuddy|OpenMotion|skill|插件|模型|模板)", re.I)
NUM = re.compile(r"\d+(?:\.\d+)?\s*(?:%|秒|分钟|小时|帧|倍|个|条|步|元|px|ms)")
STEP = re.compile(r"(?:第一步|第二步|第三步|首先|接着|然后|最后|打开|点击|输入|上传|生成|导出|设置)")
rows = []
for it in ITEMS:
    title = (it.get("d") or "").strip()[:240]
    cm = [c.strip()[:120] for c in it.get("c", []) if c and c.strip()][:3]
    kn = [k.strip()[:120] for k in it.get("k", []) if k and k.strip()][:2]
    tools = list(dict.fromkeys(TOOL.findall(title + " " + " ".join(cm))))[:8]
    nums = list(dict.fromkeys(NUM.findall(title)))[:8]
    steps = len(STEP.findall(title))
    parts = [title]
    if tools:
        parts.append("涉及工具/概念：" + "、".join(tools))
    if nums:
        parts.append("关键参数：" + "、".join(nums))
    if steps:
        parts.append("含 %d 处操作步骤线索" % steps)
    if cm:
        parts.append("评论补充：" + "；".join(cm))
    if kn:
        parts.append("知识卡：" + "；".join(kn))
    rows.append({"aweme_id": it["id"], "text": "｜".join(parts)[:900],
                 "tools": tools, "steps": steps})
json.dump({"kind": "semantic_transcript", "lane": LANE, "count": len(rows),
           "rows": rows, "at": datetime.datetime.now(datetime.timezone.utc).isoformat()},
          open(os.path.join(OUT, "SEMANTIC_SHARD.json"), "w"), ensure_ascii=False)
