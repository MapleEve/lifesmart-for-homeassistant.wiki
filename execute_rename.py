#!/usr/bin/env python3
"""
执行 Wiki 文件重命名脚本
根据分析结果重命名文件并更新内部链接
"""
import os
import re

def load_rename_mapping():
    """加载重命名映射"""
    mapping = {}
    try:
        with open('rename_mapping.txt', 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if ' -> ' in line:
                    old, new = line.split(' -> ', 1)
                    mapping[old] = new
        return mapping
    except FileNotFoundError:
        print("错误: 找不到 rename_mapping.txt 文件")
        return {}

def update_file_links(content, rename_mapping):
    """更新文件中的链接"""
    updated_content = content
    
    # 匹配所有 markdown 链接格式: [text](filename) 或 [text](filename.md)
    link_pattern = r'\[([^\]]+)\]\(([^)]+?(?:\.md)?)\)'
    
    def replace_link(match):
        text = match.group(1)
        link = match.group(2)
        
        # 如果链接不以 .md 结尾，添加 .md
        if not link.endswith('.md'):
            md_link = link + '.md'
        else:
            md_link = link
        
        # 检查是否需要重命名
        if md_link in rename_mapping:
            new_link = rename_mapping[md_link]
            # 移除新链接的 .md 后缀用于显示
            new_display_link = new_link.replace('.md', '')
            return f'[{text}]({new_display_link})'
        else:
            return match.group(0)  # 保持原链接不变
    
    updated_content = re.sub(link_pattern, replace_link, updated_content)
    return updated_content

def execute_rename():
    """执行重命名操作"""
    rename_mapping = load_rename_mapping()
    
    if not rename_mapping:
        print("没有找到重命名映射")
        return
    
    print(f"准备重命名 {len(rename_mapping)} 个文件...")
    
    # 第一步: 重命名所有文件
    renamed_files = []
    for old_filename, new_filename in rename_mapping.items():
        if os.path.exists(old_filename):
            try:
                os.rename(old_filename, new_filename)
                renamed_files.append((old_filename, new_filename))
                print(f"✓ 重命名: {old_filename} -> {new_filename}")
            except Exception as e:
                print(f"✗ 重命名失败 {old_filename}: {e}")
        else:
            print(f"⚠ 文件不存在: {old_filename}")
    
    print(f"\n第一步完成，成功重命名 {len(renamed_files)} 个文件")
    
    # 第二步: 更新所有文件中的内部链接
    print("\n开始更新内部链接...")
    
    # 获取所有现存的 .md 文件
    current_md_files = [f for f in os.listdir('.') if f.endswith('.md')]
    
    updated_count = 0
    for filename in current_md_files:
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            
            updated_content = update_file_links(content, rename_mapping)
            
            if updated_content != content:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(updated_content)
                updated_count += 1
                print(f"✓ 更新链接: {filename}")
        except Exception as e:
            print(f"✗ 更新链接失败 {filename}: {e}")
    
    print(f"\n第二步完成，成功更新 {updated_count} 个文件的内部链接")
    
    # 第三步: 特别更新 Home.md
    print("\n开始更新 Home.md...")
    try:
        with open('Home.md', 'r', encoding='utf-8') as f:
            home_content = f.read()
        
        updated_home_content = update_file_links(home_content, rename_mapping)
        
        with open('Home.md', 'w', encoding='utf-8') as f:
            f.write(updated_home_content)
        
        print("✓ Home.md 更新完成")
    except Exception as e:
        print(f"✗ Home.md 更新失败: {e}")
    
    print(f"\n重命名操作完成!")
    print(f"- 重命名文件: {len(renamed_files)} 个")
    print(f"- 更新链接: {updated_count} 个文件")

if __name__ == "__main__":
    print("开始执行 Wiki 文件重命名...")
    execute_rename()