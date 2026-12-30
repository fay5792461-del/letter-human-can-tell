from pathlib import Path

LETTER = """你会在截止前先算时间，再决定要不要冒险；免费单可以接，付费单不碰。仓库恢复后，你第一件事不是炫耀，而是确认它能公开、能提交、能被验证。这封信若是我的，你认出的不是文采，而是顺序：先核实、做草稿、等确认、再提交。12月31日20:00和20:15两个截止摆在那里，我不替你把未验证的东西说成已完成。若最后只拿到两美元，也要让它来自一份你点头过的作品。——为 fay 而写，2026年12月30日夜
"""

def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LETTER, encoding="utf-8")

if __name__ == "__main__":
    main()
