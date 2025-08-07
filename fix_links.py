#!/usr/bin/env python3
"""
修复目录结构中的链接问题
"""
import os
import re

def update_links_in_file(file_path, directories):
    """更新单个文件中的链接"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        updated_content = content
        
        # 匹配所有 markdown 链接格式: [text](filename) 或 [text](filename.md)
        # 修复正则表达式，使用原始字符串
        link_pattern = r'\[([^\]]+)\]\(([^)]+?)(?:\.md)?\)'
        
        def replace_link(match):
            text = match.group(1)
            link = match.group(2)
            
            # 添加 .md 后缀用于查找
            md_link = link if link.endswith('.md') else link + '.md'
            
            # 查找文件在各个目录中的位置
            for dir_name, folder_name in directories.items():
                if os.path.exists(folder_name):
                    potential_path = os.path.join(folder_name, md_link)
                    if os.path.exists(potential_path):
                        # 构建相对路径
                        current_dir = os.path.dirname(file_path)
                        if current_dir == '.':  # Home.md 在根目录
                            relative_path = potential_path.replace('.md', '')
                        else:
                            # 从子目录到其他目录的相对路径
                            relative_path = os.path.relpath(potential_path, current_dir).replace('.md', '')
                        
                        return f'[{text}]({relative_path})'
            
            return match.group(0)  # 如果没找到，保持原链接
        
        updated_content = re.sub(link_pattern, replace_link, updated_content)
        
        if updated_content != content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(updated_content)
            return True
        return False
        
    except Exception as e:
        print(f"✗ 更新链接失败 {file_path}: {e}")
        return False

def update_all_links():
    """更新所有文件中的链接"""
    directories = {
        'CloudAPI': 'cloud-platform-api',
        'ZigBee': 'zigbee-api', 
        'SPOT': 'spot-remote-api',
        'DeviceSpec': 'device-specifications'
    }
    
    updated_count = 0
    
    # 更新 Home.md
    if os.path.exists('Home.md'):
        if update_links_in_file('Home.md', directories):
            updated_count += 1
            print("✓ 更新 Home.md 链接")
    
    # 更新所有目录下的文件
    for dir_name, folder_name in directories.items():
        if os.path.exists(folder_name):
            for filename in os.listdir(folder_name):
                if filename.endswith('.md'):
                    file_path = os.path.join(folder_name, filename)
                    if update_links_in_file(file_path, directories):
                        updated_count += 1
                        print(f"✓ 更新 {file_path} 链接")
    
    return updated_count

if __name__ == "__main__":
    print("开始修复链接...")
    updated_count = update_all_links()
    print(f"\\n链接更新完成，更新了 {updated_count} 个文件")