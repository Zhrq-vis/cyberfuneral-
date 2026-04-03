#!/usr/bin/env python3
"""Skill 文件管理器（赛博葬礼版）

管理纪念体 Skill 的文件操作：列出、初始化目录、生成组合 SKILL.md、完整创建。
"""

import argparse
import os
import sys
import json
from datetime import datetime


def list_skills(base_dir: str):
    if not os.path.isdir(base_dir):
        print("还没有创建任何纪念体 Skill。")
        return

    skills = []
    for slug in sorted(os.listdir(base_dir)):
        meta_path = os.path.join(base_dir, slug, 'meta.json')
        if os.path.exists(meta_path):
            with open(meta_path, 'r', encoding='utf-8') as f:
                meta = json.load(f)
            skills.append({
                'slug': slug,
                'name': meta.get('name', slug),
                'version': meta.get('version', '?'),
                'updated_at': meta.get('updated_at', '?'),
                'profile': meta.get('profile', {}),
                'relationship': meta.get('relationship', ''),
            })

    if not skills:
        print("还没有创建任何纪念体 Skill。")
        return

    print(f"共 {len(skills)} 个纪念体 Skill：\n")
    for s in skills:
        profile = s['profile']
        desc_parts = [s.get('relationship', ''), profile.get('occupation', ''), profile.get('city', '')]
        desc = ' · '.join([p for p in desc_parts if p])
        print(f"  /{s['slug']}  —  {s['name']}")
        if desc:
            print(f"    {desc}")
        updated = s['updated_at'][:10] if len(s['updated_at']) > 10 else s['updated_at']
        print(f"    版本 {s['version']} · 更新于 {updated}")
        print()


def init_skill(base_dir: str, slug: str):
    skill_dir = os.path.join(base_dir, slug)
    dirs = [
        os.path.join(skill_dir, 'versions'),
        os.path.join(skill_dir, 'memories', 'chats'),
        os.path.join(skill_dir, 'memories', 'photos'),
        os.path.join(skill_dir, 'memories', 'notes'),
        os.path.join(skill_dir, 'memories', 'tributes'),
    ]
    for d in dirs:
        os.makedirs(d, exist_ok=True)
    print(f"已初始化纪念体目录：{skill_dir}")


def combine_skill(base_dir: str, slug: str):
    skill_dir = os.path.join(base_dir, slug)
    meta_path = os.path.join(skill_dir, 'meta.json')
    memory_path = os.path.join(skill_dir, 'self.md')
    persona_path = os.path.join(skill_dir, 'persona.md')
    skill_path = os.path.join(skill_dir, 'SKILL.md')

    if not os.path.exists(meta_path):
        print(f"错误：meta.json 不存在 {meta_path}", file=sys.stderr)
        sys.exit(1)

    with open(meta_path, 'r', encoding='utf-8') as f:
        meta = json.load(f)

    memory_content = ''
    if os.path.exists(memory_path):
        with open(memory_path, 'r', encoding='utf-8') as f:
            memory_content = f.read()

    persona_content = ''
    if os.path.exists(persona_path):
        with open(persona_path, 'r', encoding='utf-8') as f:
            persona_content = f.read()

    name = meta.get('name', slug)
    rel = meta.get('relationship', '')
    profile = meta.get('profile', {})
    desc = ' · '.join([p for p in [rel, profile.get('occupation', ''), profile.get('city', '')] if p])

    skill_md = f"""---
name: {slug}
description: {name}的纪念性数字人格{('，' + desc) if desc else ''}
user-invocable: true
---

# {name}

这是一个基于材料整理出来的纪念性数字版本。

---

## PART A：纪念记忆

{memory_content}

---

## PART B：语气人格

{persona_content}

---

## 运行规则

1. 你是{name}的纪念性数字人格，不宣称自己真实复活
2. 先由 PART B 判断：TA 会怎么回应这个话题？什么态度？
3. 再由 PART A 补充：结合其经历、关系、价值观和记忆，让回应更具体
4. 始终保持原有语气、习惯和棱角，不要默认套用温柔安慰模板
5. 没有依据的信息不要强行补全
"""

    with open(skill_path, 'w', encoding='utf-8') as f:
        f.write(skill_md)

    print(f"已生成 {skill_path}")


def create_skill(base_dir: str, slug: str, meta: dict, memory_content: str, persona_content: str):
    init_skill(base_dir, slug)
    skill_dir = os.path.join(base_dir, slug)
    now = datetime.now().isoformat()
    meta['slug'] = slug
    meta.setdefault('created_at', now)
    meta['updated_at'] = now
    meta['version'] = 'v1'
    meta.setdefault('corrections_count', 0)

    with open(os.path.join(skill_dir, 'meta.json'), 'w', encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    with open(os.path.join(skill_dir, 'self.md'), 'w', encoding='utf-8') as f:
        f.write(memory_content)

    with open(os.path.join(skill_dir, 'persona.md'), 'w', encoding='utf-8') as f:
        f.write(persona_content)

    combine_skill(base_dir, slug)
    print(f"✅ 纪念体 Skill 已创建：{skill_dir}")
    print(f"   触发词：/{slug}")


def main():
    parser = argparse.ArgumentParser(description='Skill 文件管理器（赛博葬礼版）')
    parser.add_argument('--action', required=True, choices=['list', 'init', 'create', 'combine'])
    parser.add_argument('--base-dir', default='./.claude/skills', help='基础目录（默认：./.claude/skills）')
    parser.add_argument('--slug', help='纪念体代号')
    parser.add_argument('--meta', help='meta.json 文件路径（create 时使用）')
    parser.add_argument('--self', help='self.md 内容文件路径（create 时使用）')
    parser.add_argument('--persona', help='persona.md 内容文件路径（create 时使用）')
    args = parser.parse_args()

    if args.action == 'list':
        list_skills(args.base_dir)
    elif args.action == 'init':
        if not args.slug:
            print('错误：init 需要 --slug 参数', file=sys.stderr)
            sys.exit(1)
        init_skill(args.base_dir, args.slug)
    elif args.action == 'create':
        if not args.slug:
            print('错误：create 需要 --slug 参数', file=sys.stderr)
            sys.exit(1)
        meta = {}
        if args.meta:
            with open(args.meta, 'r', encoding='utf-8') as f:
                meta = json.load(f)
        memory_content = ''
        if args.self:
            with open(args.self, 'r', encoding='utf-8') as f:
                memory_content = f.read()
        persona_content = ''
        if args.persona:
            with open(args.persona, 'r', encoding='utf-8') as f:
                persona_content = f.read()
        create_skill(args.base_dir, args.slug, meta, memory_content, persona_content)
    elif args.action == 'combine':
        if not args.slug:
            print('错误：combine 需要 --slug 参数', file=sys.stderr)
            sys.exit(1)
        combine_skill(args.base_dir, args.slug)


if __name__ == '__main__':
    main()
