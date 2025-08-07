#!/usr/bin/env python3
"""
修复 GitHub Wiki 子目录链接问题
GitHub Wiki 中子目录文件需要使用 "directory-filename" 格式的链接
"""
import os
import re

def update_wiki_links():
    """更新所有 Wiki 文件中的链接以适配 GitHub Wiki 格式"""
    
    directories = {
        'cloud-platform-api': 'cloud-platform-api',
        'zigbee-api': 'zigbee-api', 
        'spot-remote-api': 'spot-remote-api',
        'device-specifications': 'device-specifications'
    }
    
    updated_count = 0
    
    # 处理 Home.md 和所有子目录文件
    all_files = ['Home.md']
    for dir_name in directories.keys():
        if os.path.exists(dir_name):
            for filename in os.listdir(dir_name):
                if filename.endswith('.md'):
                    all_files.append(os.path.join(dir_name, filename))
    
    for file_path in all_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            updated_content = content
            
            # 匹配所有 markdown 链接格式: [text](filename) 或 [text](directory/filename)
            link_pattern = r'\\[([^\\]]+)\\]\\(([^)]+?)(?:\\.md)?\\)'
            
            def replace_link(match):
                text = match.group(1)
                link = match.group(2)
                
                # 如果链接包含目录路径，转换为 GitHub Wiki 格式
                if '/' in link:
                    parts = link.split('/')
                    if len(parts) == 2:
                        dir_name, filename = parts
                        # GitHub Wiki 格式: directory-filename (移除.md)
                        wiki_link = f"{dir_name}-{filename}"
                        return f'[{text}]({wiki_link})'
                
                return match.group(0)  # 保持原链接不变
            
            updated_content = re.sub(link_pattern, replace_link, updated_content)
            
            if updated_content != content:
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(updated_content)
                updated_count += 1
                print(f"✓ 更新 {file_path} 中的 Wiki 链接")
                
        except Exception as e:
            print(f"✗ 更新链接失败 {file_path}: {e}")
    
    return updated_count

if __name__ == "__main__":
    print("开始修复 GitHub Wiki 链接格式...")
    updated_count = update_wiki_links()
    print(f"\\n完成！更新了 {updated_count} 个文件的链接")