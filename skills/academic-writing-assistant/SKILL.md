---
name: "academic-writing-assistant"
description: "优化学术写作内容，降低AIGC检测率，优化学术用语。Invoke when user asks '润色论文' or '降低AIGC' or '优化学术用语'."
---

# Academic Writing Assistant

优化学术写作内容，降低AIGC检测率，优化学术用语，检查逻辑连贯性。

## When to Use

- 用户说"润色论文"
- 用户说"降低AIGC"
- 用户说"优化学术用语"
- 需要改进写作质量时

## Capabilities

1. **降低AIGC检测率**
   - 分析文本特征（句式、词汇、结构）
   - 提供具体的修改建议
   - 提供修改示例
   - 解释修改原因

2. **学术用语优化**
   - 识别口语化表达
   - 转换为学术用语
   - 保持原意不变
   - 提供同义词建议

3. **逻辑连贯性检查**
   - 分析段落间逻辑关系
   - 识别逻辑断裂或跳跃
   - 提供过渡句建议
   - 检查章节衔接

4. **写作建议**
   - 根据上下文提供建议
   - 解释建议原因
   - 提供优秀示例
   - 支持多种写作风格

## Usage

```python
from academic_writing_assistant import WritingAssistant

wa = WritingAssistant()

# 降低AIGC检测率
result = wa.reduce_aigc(text)
print(result.suggestions)
print(result.revised_text)

# 优化学术用语
result = wa.optimize_academic_language(text)
print(result.changes)

# 检查逻辑连贯性
result = wa.check_logic_coherence(chapter_text)
print(result.issues)
print(result.suggestions)
```

## AIGC优化策略

1. **句式多样化**
   - 长短句交替
   - 避免重复句式
   - 使用不同的连接词

2. **词汇替换**
   - 使用同义词
   - 避免高频词重复
   - 增加专业术语

3. **结构调整**
   - 增加过渡句
   - 调整段落顺序
   - 增加具体案例

4. **个性化内容**
   - 增加个人经历
   - 增加具体数据
   - 增加调试过程

## Academic Language Patterns

### 口语化 → 学术化
- "我觉得" → "本研究认为"
- "很多" → "大量"
- "挺好的" → "效果显著"
- "做了实验" → "开展了实验研究"

### 常用学术表达
- "基于...方法"
- "通过...分析"
- "结果表明"
- "综上所述"
- "本研究提出"

## Implementation Notes

- 使用NLP技术分析文本
- 维护学术用语词库
- 使用规则+模型混合方法
- 提供修改前后对比
