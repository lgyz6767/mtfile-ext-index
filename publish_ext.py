#!/usr/bin/env python3
import json, os, hashlib, shutil

EXT_ID = "com.lgyz.mt.ext.avplayer"
PKG_NAME = "MTAVPlayerExt.mtextra"
SRC = "/home/user/Doubao/chats/38454134684708866/MT-Manager-UNOFFICIAL-iOS-Editon/extensions/avplayer"
VERSION = "1.2.1"

def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()

def entry(sz, sha):
    return {
        "id": EXT_ID,
        "name": "AV 播放器 + 格式转换",
        "version": VERSION,
        "author": "lgyz",
        "description": "内置 FFmpeg 6.1.1：MKV/AVI/RMVB/WMV/FLV/OGV/ASF/MXF/DV 等封装自动换封装或硬件转码后播放，APE/WV/TTA/MPC/DSF/RA 等冷门音频同样支持；「打开方式…」里带格式转换器（MP4/MOV/MKV/AVI/GIF/M4A/WAV/FLAC/Opus/首帧截图）和 FFmpeg 自检。完全离线。",
        "category": "播放器",
        "icon": "play.rectangle.fill",
        "iconImage": "icon.png",
        "size": sz,
        "sha256": sha,
        "download": f"{EXT_ID}/{PKG_NAME}",
        "format": "mtextra",
    }

def publish(repo_root, with_files):
    pkg = os.path.join(SRC, PKG_NAME)
    sz, sha = os.path.getsize(pkg), sha256(pkg)
    if with_files:
        dst_dir = os.path.join(repo_root, "repo/ext", EXT_ID)
        os.makedirs(dst_dir, exist_ok=True)
        shutil.copy2(pkg, os.path.join(dst_dir, PKG_NAME))
        shutil.copy2(os.path.join(SRC, "manifest.json"), os.path.join(dst_dir, "manifest.json"))
        shutil.copy2(os.path.join(SRC, "icon.png"), os.path.join(dst_dir, "icon.png"))
        idx_path = os.path.join(repo_root, "repo/ext/index.json")
    else:
        idx_path = os.path.join(repo_root, "index.json")
    with open(idx_path) as f:
        d = json.load(f)
    exts = [e for e in d["extensions"] if e.get("id") != EXT_ID]
    exts.insert(0, entry(sz, sha))
    d["extensions"] = exts
    with open(idx_path, "w") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("published", idx_path, sz, sha[:16])

for root, files in [("/home/user/ghpages", True), ("/home/user/mtindex", False)]:
    if os.path.isdir(root):
        publish(root, files)
    else:
        print("missing", root)
