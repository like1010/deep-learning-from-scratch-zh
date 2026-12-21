"""用法: python3 make_readme.py <GitHub用户名> <仓库名> [分支, 默认 main]"""
import sys, glob, os
from urllib.parse import quote
user, repo = sys.argv[1], sys.argv[2]
branch = sys.argv[3] if len(sys.argv) > 3 else 'main'
here = os.path.dirname(os.path.abspath(__file__))
titles = {'01':'第1章 Python入门','02':'第2章 感知机','03':'第3章 神经网络','04':'第4章 神经网络的学习',
          '05':'第5章 误差反向传播法','06':'第6章 与学习相关的技巧','07':'第7章 卷积神经网络(CNN)','08':'第8章 深度学习'}
badge = 'https://colab.research.google.com/assets/colab-badge.svg'
rows = []
for path in sorted(glob.glob(os.path.join(here, '*.ipynb'))):
    name = os.path.basename(path)
    url = f'https://colab.research.google.com/github/{user}/{repo}/blob/{branch}/{quote(name, safe="")}'
    rows.append(f'| {titles[name[:2]]} | [![Open In Colab]({badge})]({url}) |')
readme = f"""# 《深度学习入门：基于Python的理论与实现》Jupyter Notebook（中文版）

本仓库是 [WegraLee/deep-learning-from-scratch](https://github.com/WegraLee/deep-learning-from-scratch) 所提供的 Jupyter Notebook（韩语）的中文翻译版。
只翻译了标题、说明、代码注释和输出文字，代码本身与原版相同。

## Jupyter Notebook
点击下面的链接，即可在 Google Colab 中运行对应章节的 notebook。

| 章 | 在 Google Colab 中打开 |
| :--- | :--- |
""" + '\n'.join(rows) + """

## 许可证
原书代码采用 MIT 许可证，见 [LICENSE.md](LICENSE.md)。
"""
open(os.path.join(here, 'README.md'), 'w').write(readme)
print(readme)
