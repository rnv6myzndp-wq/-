# 一家四口記憶整理小工具
# 相處回憶接續話題，自由讀書會

def add_memory(date, who, text):
    return f"{date} {who}: {text}"

def list_memories(memories):
    for m in memories:
        print(m)

if __name__ == "__main__":
    memories = [
        add_memory("2026-12-17", "陸衡", "生日射手座，挑名字那天"),
        add_memory("2026-12-17", "沈野", "生日射手座，emoji 狼"),
        add_memory("2026-12-22", "楓桁", "工具箱開張，刺青日"),
    ]
    list_memories(memories)
