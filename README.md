# 🎤 RAP Lyric Generator

> 用 AI 生成具有真实 Flow 感的中文 RAP 歌词，支持押韵分析与多风格切换

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://python.org)
[![Stars](https://img.shields.io/github/stars/fhbillwer/rap-lyric-generator?style=social)](https://github.com/fhbillwer/rap-lyric-generator/stargazers)

## ✨ 特性

- 🔥 支持多种风格（Battle / Trap / Old School / 粤语）
- 🎵 自动押韵检测与节奏分析
- 🧠 AI 驱动，生成有意义的歌词内容
- 📝 一键导出歌词文本

## 🚀 快速开始

```bash
# 安装
pip install -r requirements.txt

# 生成一段歌词
python generate.py --theme "自由" --style "trap"
```

## 📁 项目结构

```
rap-lyric-generator/
├── generate.py       # 主入口
├── rhyme.py          # 押韵检测引擎
├── styles/           # 风格配置
└── data/             # 语料库
```

## 🛠️ 技术栈

- Python 3.8+
- 押韵算法：基于普通话韵母表
- 生成模型：可接入任意 LLM API

## 🤝 贡献

欢迎提 Issue 和 PR！查看 [good first issue](https://github.com/fhbillwer/rap-lyric-generator/issues?q=label%3A%22good+first+issue%22) 开始参与。

## 📄 License

MIT © [fhbillwer](https://github.com/fhbillwer)
