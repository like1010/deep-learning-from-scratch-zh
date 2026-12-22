"""用法: python3 make_readme.py <GitHub用户名> <仓库名> [分支, 默认 main]"""
import sys, glob, os
from urllib.parse import quote
user, repo = sys.argv[1], sys.argv[2]
branch = sys.argv[3] if len(sys.argv) > 3 else 'main'
here = os.path.dirname(os.path.abspath(__file__))
titles = {'01':'第1章 Python入门','02':'第2章 感知机','03':'第3章 神经网络','04':'第4章 神经网络的学习',
          '05':'第5章 误差反向传播法','06':'第6章 与学习相关的技巧','07':'第7章 卷积神经网络(CNN)','08':'第8章 深度学习','09':'小项目 认出你手写的数字'}
badge = 'https://colab.research.google.com/assets/colab-badge.svg'
rows = []
for path in sorted(glob.glob(os.path.join(here, '*.ipynb'))):
    name = os.path.basename(path)
    url = f'https://colab.research.google.com/github/{user}/{repo}/blob/{branch}/{quote(name, safe="")}'
    rows.append(f'| {titles[name[:2]]} | [![Open In Colab]({badge})]({url}) |')
readme = f"""# 深度学习入门 · 动手笔记（Jupyter Notebook）

配合《深度学习入门：基于Python的理论与实现》（斋藤康毅 著）学习用的 Colab 笔记：8 章讲解，加 1 个动手小项目。
面向**完全零基础**的读者，按书的目录逐节讲解：
- 每节先用**一句话**说清讲什么，再用**生活中的例子**讲直观含义，能用表格就不用公式；
- 公式都放进“📐 想看公式（可以跳过）”折叠框，不看也不影响往下学；
- 新术语当场用“📖 新词”解释，每章开头有新词表；
- 代码几乎每一行都有中文注释，运行前说明“这段代码做什么”，运行后说明“你会看到”；
- 每节结尾有“记住这一点就够了”，另有“💡 延伸”“动手试试”（答案折叠）、本章小结和常见疑问；
- 难懂的地方配有**示意图**（全部自己绘制），每个大节后有 **🧩 自测**，选完答案马上告诉你对不对；
- 每一节标题下标了**对应的书页**（人民邮电出版社中文版），重点小节还配了**讲解视频**。

## 在 Google Colab 中打开
点击按钮即可在 Colab 中运行对应章节（无需安装任何东西）。

| 章 | 在 Google Colab 中打开 |
| :--- | :--- |
""" + '\n'.join(rows) + """

## 学习路线
每一节都标了 **⭐ 必学** 或 **☕ 选学**。
1. **第一遍**：第 1～5 章只看 ⭐ 必学，每个大节后做一下 🧩 自测。选学部分不用读，但里面的代码也点一下运行，后面可能会用到。
2. **玩一玩**：打开“小项目”，自己写数字让网络来猜。
3. **第二遍**：第 6～8 章先看 ⭐ 必学，再回头挑感兴趣的 ☕ 选学。

Python 完全没学过的话，第 1 章慢慢来，多改几个数字试试。第 5 章最难，看不懂就先看图。

## 配套视频
每章开头有一张“🎬 本章配套视频”表，写明了作者、时长、语言和难度。如果只想看几个，先看这 5 个（都有中文字幕，作者 3Blue1Brown）：
1. [神经网络的结构](https://www.bilibili.com/video/BV1bx411M7Zx/)：看完第 3 章 3.1 节后看，19 分钟
2. [梯度下降法](https://www.bilibili.com/video/BV1Ux411j7ri/)：看完第 4 章 4.4 节后看，21 分钟
3. [直观理解反向传播](https://www.bilibili.com/video/BV16x411V7Qg/?p=1)：学第 5 章之前看，14 分钟
4. [反向传播的微积分原理](https://www.bilibili.com/video/BV16x411V7Qg/?p=2)：学完第 5 章后看，10 分钟，稍难
5. [什么是卷积](https://www.bilibili.com/video/BV1Vd4y1e7pj/)：看完第 7 章 7.2 节后看，23 分钟

视频版权归各自作者所有，这里只放链接。

## 使用说明
- 第一次运行时，会弹出“此笔记本并非由 Google 创建”的提示。这是正常的，点“仍然运行”。
- 提示“会话太多”时，点“管理会话”，把不用的旧会话结束掉。免费版同时只能运行一章。
- 标着 🔧 的工具代码已经收起来，只管运行，不用看懂。
- 从上到下依次运行，或用菜单“代码执行程序 → 全部运行”。第 3 章起会自动下载 MNIST 数据集和预训练权重。
- 看到 `NameError: name ... is not defined`，说明前面的单元还没运行；Colab 断开重连后也要从头再运行一遍。
- 想保存自己的修改：在 Colab 中选择“文件 → 在云端硬盘中保存一份副本”。
- 训练单元比较耗时（标有 ⏱），运行时左边会转圈，耐心等它结束；嫌慢可以调小 epoch 数。
- 整章“全部运行”的时间（Colab 免费版实测）：第 1～3 章各不到 1 分钟，第 4 章约 6 分钟，第 5 章约 1 分钟，第 6 章约 14 分钟，第 7 章约 8 分钟，第 8 章约 3 分钟，小项目约 1 分半。

## 代码来源与许可证
- notebook 中的示例代码来自原书官方代码仓库 [oreilly-japan/deep-learning-from-scratch](https://github.com/oreilly-japan/deep-learning-from-scratch)（MIT 许可证，Copyright (c) 2016 Koki Saitoh），见 [LICENSE.md](LICENSE.md)。
- 运行时下载的数据集和权重文件来自 [WegraLee/deep-learning-from-scratch](https://github.com/WegraLee/deep-learning-from-scratch)。
- 说明文字和示意图为本仓库原创，仅供学习参考；完整内容请阅读原书。
"""
open(os.path.join(here, 'README.md'), 'w').write(readme)
print(readme)
