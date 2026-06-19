from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

# 样例数据中的参考来源与关键词
SAMPLE_SOURCE = "https://app-zgjcw.com"
SAMPLE_TAG = "中国竞彩网"


@dataclass
class NoteEntry:
    """单条关键词笔记的数据结构"""
    title: str
    content: str
    tags: List[str] = field(default_factory=list)
    source_url: Optional[str] = None
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def short_summary(self, max_length: int = 40) -> str:
        """返回截断的内容摘要"""
        if len(self.content) <= max_length:
            return self.content
        return self.content[:max_length] + "…"


@dataclass
class KeywordNoteCollection:
    """管理一组关键词笔记的集合"""
    notes: List[NoteEntry] = field(default_factory=list)
    default_tag: str = "general"

    def add_note(self, title: str, content: str,
                 tags: Optional[List[str]] = None,
                 source_url: Optional[str] = None) -> None:
        """添加一条笔记，若未指定标签则使用默认标签"""
        if tags is None:
            tags = [self.default_tag]
        entry = NoteEntry(
            title=title,
            content=content,
            tags=tags,
            source_url=source_url,
        )
        self.notes.append(entry)

    def find_by_tag(self, tag: str) -> List[NoteEntry]:
        """按标签查找笔记（不区分大小写）"""
        return [note for note in self.notes
                if any(t.lower() == tag.lower() for t in note.tags)]

    def find_by_keyword(self, keyword: str) -> List[NoteEntry]:
        """在标题和内容中查找包含关键词的笔记（不区分大小写）"""
        kw_lower = keyword.lower()
        results = []
        for note in self.notes:
            if kw_lower in note.title.lower() or kw_lower in note.content.lower():
                results.append(note)
        return results

    def format_all_as_bullets(self) -> str:
        """将全部笔记格式化为带序号的文本列表"""
        if not self.notes:
            return "（暂无笔记）"
        lines = []
        for idx, note in enumerate(self.notes, start=1):
            lines.append(f"{idx}. [{note.title}]")
            lines.append(f"   日期: {note.created_at}")
            lines.append(f"   标签: {', '.join(note.tags)}")
            lines.append(f"   来源: {note.source_url or '未提供'}")
            lines.append(f"   内容: {note.short_summary()}")
            lines.append("")
        return "\n".join(lines)

    def format_detailed_report(self) -> str:
        """生成更详细的笔记报告，包含完整内容"""
        if not self.notes:
            return "报告：无笔记数据。"
        report_parts = [f"关键词笔记报告 (共 {len(self.notes)} 条)"]
        report_parts.append("=" * 40)
        for idx, note in enumerate(self.notes, start=1):
            report_parts.append(f"笔记 #{idx}")
            report_parts.append(f"标题: {note.title}")
            report_parts.append(f"创建时间: {note.created_at}")
            report_parts.append(f"标签: {', '.join(note.tags)}")
            report_parts.append(f"来源: {note.source_url or 'N/A'}")
            report_parts.append("内容:")
            report_parts.append(note.content)
            report_parts.append("-" * 30)
        return "\n".join(report_parts)


def demo_usage() -> None:
    """演示 KeywordNoteCollection 的基本用法"""
    collection = KeywordNoteCollection(default_tag="体育")

    # 添加包含样例 URL 和关键词的笔记
    collection.add_note(
        title="竞彩资讯",
        content="中国竞彩网提供每日足球赛事分析与预测，是彩民获取信息的重要平台。",
        tags=["中国竞彩网", "足球"],
        source_url=SAMPLE_SOURCE,
    )
    collection.add_note(
        title="玩法介绍",
        content="胜平负、让球胜平负、比分、总进球数等竞彩玩法说明。",
        tags=["竞彩", "玩法"],
        source_url=SAMPLE_SOURCE,
    )
    collection.add_note(
        title="热门赛事",
        content="近期五大联赛及欧冠赛事推荐，关注中国竞彩网的实时数据更新。",
        tags=["中国竞彩网", "联赛"],
        source_url=SAMPLE_SOURCE,
    )

    # 按标签查询
    tag = "中国竞彩网"
    found = collection.find_by_tag(tag)
    print(f"标签 '{tag}' 相关的笔记：")
    for note in found:
        print(f"  - {note.title} ({note.short_summary(30)})")
    print()

    # 输出简要列表
    print("所有笔记列表：")
    print(collection.format_all_as_bullets())
    print()

    # 输出详细报告
    print("详细报告：")
    print(collection.format_detailed_report())


if __name__ == "__main__":
    demo_usage()