# 深度学习入门 · 动手笔记（Jupyter Notebook）

配合《深度学习入门：基于Python的理论与实现》（斋藤康毅 著）学习用的 8 章 Colab 笔记。
面向零基础读者：每章按书的目录逐节组织，先用生活中的例子讲直观含义，再给公式并逐个解释符号，配上手算例子和可以直接运行的代码。
每节末尾有“💡 延伸”介绍相关的补充知识（包括书出版之后的新发展），并有“动手试试”小练习（参考答案默认折叠）；章末附本章小结和常见疑问。

## 在 Google Colab 中打开
点击按钮即可在 Colab 中运行对应章节（无需安装任何东西）。

| 章 | 在 Google Colab 中打开 |
| :--- | :--- |
| 第1章 Python入门 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/like1010/deep-learning-from-scratch-zh/blob/main/01_Python%E5%85%A5%E9%97%A8.ipynb) |
| 第2章 感知机 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/like1010/deep-learning-from-scratch-zh/blob/main/02_%E6%84%9F%E7%9F%A5%E6%9C%BA.ipynb) |
| 第3章 神经网络 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/like1010/deep-learning-from-scratch-zh/blob/main/03_%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C.ipynb) |
| 第4章 神经网络的学习 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/like1010/deep-learning-from-scratch-zh/blob/main/04_%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%E7%9A%84%E5%AD%A6%E4%B9%A0.ipynb) |
| 第5章 误差反向传播法 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/like1010/deep-learning-from-scratch-zh/blob/main/05_%E8%AF%AF%E5%B7%AE%E5%8F%8D%E5%90%91%E4%BC%A0%E6%92%AD%E6%B3%95.ipynb) |
| 第6章 与学习相关的技巧 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/like1010/deep-learning-from-scratch-zh/blob/main/06_%E4%B8%8E%E5%AD%A6%E4%B9%A0%E7%9B%B8%E5%85%B3%E7%9A%84%E6%8A%80%E5%B7%A7.ipynb) |
| 第7章 卷积神经网络(CNN) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/like1010/deep-learning-from-scratch-zh/blob/main/07_%E5%8D%B7%E7%A7%AF%E7%A5%9E%E7%BB%8F%E7%BD%91%E7%BB%9C%28CNN%29.ipynb) |
| 第8章 深度学习 | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/like1010/deep-learning-from-scratch-zh/blob/main/08_%E6%B7%B1%E5%BA%A6%E5%AD%A6%E4%B9%A0.ipynb) |

## 使用说明
- 从上到下依次运行即可。第 3 章起会自动下载 MNIST 数据集和预训练权重。
- 想保存自己的修改：在 Colab 中选择“文件 → 在云端硬盘中保存一份副本”。
- 第 6～8 章的训练单元比较耗时，可以在 Colab 里把运行时切换为 GPU，或调小 epoch 数。

## 代码来源与许可证
- notebook 中的示例代码来自原书官方代码仓库 [oreilly-japan/deep-learning-from-scratch](https://github.com/oreilly-japan/deep-learning-from-scratch)（MIT 许可证，Copyright (c) 2016 Koki Saitoh），见 [LICENSE.md](LICENSE.md)。
- 运行时下载的数据集和权重文件来自 [WegraLee/deep-learning-from-scratch](https://github.com/WegraLee/deep-learning-from-scratch)。
- 说明文字为本仓库原创，仅供学习参考；完整内容请阅读原书。
