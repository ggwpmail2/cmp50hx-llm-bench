def line(item):
    mark = "x" if item["done"] else " "
    tags = " ".join("#" + t for t in item.get("tags", []))
    return f"[{mark}] {item['id']}: {item['text']} {tags}".rstrip()
