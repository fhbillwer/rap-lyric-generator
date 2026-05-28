# 推广工具包 — rap-lyric-generator

> 项目地址：https://github.com/fhbillwer/rap-lyric-generator

---

## 1. 提交 Awesome-Chinese-NLP（最高优先）

**目标 repo**：https://github.com/crownpku/Awesome-Chinese-NLP（7926 ⭐）

**操作步骤**：
1. Fork `crownpku/Awesome-Chinese-NLP`
2. 在合适分类下（Tools / Fun）添加一行：
   ```
   * [rap-lyric-generator](https://github.com/fhbillwer/rap-lyric-generator) - AI-powered Mandarin RAP lyric generator with rhyme detection and multi-style support
   ```
3. PR 标题：`Add rap-lyric-generator to Tools section`

---

## 2. V2EX 发帖（中文社区）

**节点**：Programming / Share

**标题**：
```
我做了一个中文 RAP 押韵生成器，自动检测韵脚 + 三种风格切换
```

**正文**：
```
项目地址：https://github.com/fhbillwer/rap-lyric-generator

做这个的原因是想写 RAP 但总押不好韵，索性用代码解决这个问题。

功能：
- 输入任意中文歌词，自动分析韵脚（an / ang / ing 等韵母）
- 返回押韵方案（AABB / ABAB / AAAA）
- 支持三种风格生成：Trap / Battle / Old School

用法：
    python generate.py --theme 自由 --style trap

输出：
    [Trap] — Theme: 自由
    Rhyme scheme: AAAA
    ──────────────────────────────
    自由在我心里燃烧
    没有什么能让我煎熬
    一步一步向前跑
    站在顶端我骄傲
    [Hook]
    自由在我心里燃烧
    自由在我心里燃烧

目前 22 个测试全过，v0.1.0 已发布。
有想加粤语支持的朋友欢迎提 PR，issue #3 已经列好了步骤。
```

---

## 3. 掘金文章（技术社区）

**标题**：
```
用 Python 给 RAP 歌词做押韵检测：pypinyin + 韵母映射表实现
```

**文章结构**：
```
## 背景
（一段写 RAP 遇到押韵问题的故事）

## 核心思路
汉字 → pypinyin → 韵母 → FINALS_MAP 归一化 → 分组匹配

## 关键代码
（粘贴 rhyme.py 核心部分）

## 效果演示
（粘贴 CLI 输出）

## 项目地址
https://github.com/fhbillwer/rap-lyric-generator
欢迎 Star 和 PR ⭐
```

---

## 4. Twitter/X 推文

**英文推文**：
```
Built a Mandarin RAP lyric generator that:

🎤 detects rhyme schemes (AABB/ABAB/AAAA) from Chinese lyrics
🔥 generates verses in Trap / Battle / Old School styles
✅ 22 tests passing

python generate.py --theme 自由 --style trap

GitHub: https://github.com/fhbillwer/rap-lyric-generator

#buildinpublic #Python #NLP #opensource
```

---

## 5. Reddit

**子版块**：r/Python、r/learnpython、r/MachineLearning

**标题**：
```
I built a Mandarin Chinese RAP lyric generator with rhyme detection in Python
```

**正文**：
```
Just released v0.1.0 of rap-lyric-generator.

It detects rhyme finals from Chinese characters using pypinyin,
groups lines by rhyme scheme, and generates styled verses (Trap/Battle/Old School).

GitHub: https://github.com/fhbillwer/rap-lyric-generator

Happy to discuss the approach or take feature suggestions!
```

---

## 时间线建议

| 时间 | 动作 |
|------|------|
| 今天 | 提交 Awesome-Chinese-NLP PR |
| 今天 | 发 V2EX 帖子 |
| 本周 | 发掘金文章（带代码讲解） |
| 本周 | 发 Twitter/X 推文 |
| 下周 | 发 Reddit（r/Python） |
