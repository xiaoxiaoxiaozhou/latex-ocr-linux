from pix2tex.cli import LatexOCR
from PIL import ImageGrab
import sys

# 1. 初始化模型（只有第一次运行慢，后面很快）
print("⚡️ 正在加载 LaTeX-OCR 模型，请稍候...")
try:
    model = LatexOCR()
    print("✅ 模型加载完毕！")
except Exception as e:
    print(f"❌ 模型加载失败，可能是缺少参数，尝试默认初始化...")
    # 备用初始化方案
    from pix2tex.model.checkpoints.get_latest_checkpoint import download_checkpoints
    download_checkpoints()
    model = LatexOCR()

print("\n" + "="*40)
print("   📷  极客版 LaTeX 截图识别工具")
print("="*40)
print("👉 使用方法：")
print("1. 使用系统快捷键截图 (Shift + PrtSc) 并选择【复制到剪贴板】")
print("2. 在这里按【回车键】开始识别")
print("3. 输入 'q' 并回车退出")
print("="*40 + "\n")

while True:
    cmd = input(">> 截图好了吗？按回车识别 (q退出): ")
    if cmd.lower() == 'q':
        break
    
    # 获取剪贴板图片
    try:
        img = ImageGrab.grabclipboard()
    except Exception as e:
        print(f"⚠️ 读取剪贴板出错: {e}")
        continue

    if img is None:
        print("⚠️ 剪贴板里空的！请先按 Shift+PrtSc 截图并选'复制'。")
        continue
        
    try:
        # 开始识别
        print("⏳ 正在识别...", end="\r")
        result = model(img)
        print("\n" + "-"*20 + " 结果 " + "-"*20)
        print(result) # 这里打印出来的就是 LaTeX 代码
        print("-" * 46 + "\n")
    except Exception as e:
        print(f"\n❌ 识别出错: {e}")

