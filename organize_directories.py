#!/usr/bin/env python3
"""
将 Wiki 文件按类型组织到目录结构中
"""
import os
import re

def create_directory_structure():
    """创建目录结构并移动文件"""
    
    # 定义目录结构
    directories = {
        'CloudAPI': 'cloud-platform-api',
        'ZigBee': 'zigbee-api', 
        'SPOT': 'spot-remote-api',
        'DeviceSpec': 'device-specifications'
    }
    
    # 创建目录
    for dir_name, folder_name in directories.items():
        if not os.path.exists(folder_name):
            os.makedirs(folder_name)
            print(f"✓ 创建目录: {folder_name}")
    
    # 移动文件
    moved_files = []
    
    # 获取所有需要移动的文件
    for filename in os.listdir('.'):
        if not filename.endswith('.md'):
            continue
            
        # 跳过特殊文件
        if filename in ['Home.md', 'README.md']:
            continue
            
        # 确定目标目录
        target_dir = None
        new_filename = filename
        
        for prefix, folder_name in directories.items():
            if filename.startswith(f'{prefix}-'):
                target_dir = folder_name
                # 移除前缀
                new_filename = filename[len(prefix)+1:]
                break
        
        # 对于没有前缀的文件，根据内容或名称判断分类
        if target_dir is None:
            # 检查文件内容关键词来分类
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                if any(keyword in content for keyword in ["ZigBee", "zigbee", "ALM0001", "ExecuteDoorLockCommand"]):
                    target_dir = directories['ZigBee']
                elif any(keyword in content for keyword in ["超级碗", "SPOT", "遥控器", "红外码", "GetCategory"]):
                    target_dir = directories['SPOT']
                elif any(keyword in content for keyword in ["设备规格", "Outlet Series", "Switch Series", "插座系列", "开关系列"]):
                    target_dir = directories['DeviceSpec']
                else:
                    target_dir = directories['CloudAPI']
                    
            except Exception as e:
                print(f"⚠ 无法读取文件 {filename}: {e}")
                target_dir = directories['CloudAPI']  # 默认分类
        
        # 移动文件
        if target_dir:
            old_path = filename
            new_path = os.path.join(target_dir, new_filename)
            
            try:
                os.rename(old_path, new_path)
                moved_files.append((old_path, new_path))
                print(f"✓ 移动: {old_path} -> {new_path}")
            except Exception as e:
                print(f"✗ 移动失败 {old_path}: {e}")
    
    return moved_files, directories

def update_links_in_file(file_path, file_mapping, directories):
    """更新单个文件中的链接"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        updated_content = content
        
        # 匹配所有 markdown 链接格式: [text](filename) 或 [text](filename.md)
        link_pattern = r'\\[([^\\]]+)\\]\\(([^)]+?)(?:\\.md)?\\)'
        
        def replace_link(match):
            text = match.group(1)
            link = match.group(2)
            
            # 添加 .md 后缀用于查找
            md_link = link if link.endswith('.md') else link + '.md'
            
            # 查找文件的新位置
            for old_path, new_path in file_mapping:
                old_basename = os.path.basename(old_path)
                new_basename = os.path.basename(new_path)
                
                if md_link == old_basename or md_link == new_basename:
                    # 构建相对路径
                    current_dir = os.path.dirname(file_path)
                    if current_dir == '.':  # Home.md 在根目录
                        relative_path = new_path.replace('.md', '')
                    else:
                        # 从子目录到其他目录的相对路径
                        relative_path = os.path.relpath(new_path, current_dir).replace('.md', '')
                    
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

def update_all_links(file_mapping, directories):
    """更新所有文件中的链接"""
    updated_count = 0
    
    # 更新 Home.md
    if os.path.exists('Home.md'):
        if update_links_in_file('Home.md', file_mapping, directories):
            updated_count += 1
            print("✓ 更新 Home.md 链接")
    
    # 更新所有目录下的文件
    for dir_name, folder_name in directories.items():
        if os.path.exists(folder_name):
            for filename in os.listdir(folder_name):
                if filename.endswith('.md'):
                    file_path = os.path.join(folder_name, filename)
                    if update_links_in_file(file_path, file_mapping, directories):
                        updated_count += 1
                        print(f"✓ 更新 {file_path} 链接")
    
    return updated_count

if __name__ == "__main__":
    print("开始创建目录结构并移动文件...")
    
    # 创建目录并移动文件
    file_mapping, directories = create_directory_structure()
    print(f"\\n移动完成，共处理 {len(file_mapping)} 个文件")
    
    # 更新链接
    print("\\n开始更新链接...")
    updated_count = update_all_links(file_mapping, directories)
    print(f"\\n链接更新完成，更新了 {updated_count} 个文件")
    
    print("\\n目录结构:")
    for dir_name, folder_name in directories.items():
        if os.path.exists(folder_name):
            file_count = len([f for f in os.listdir(folder_name) if f.endswith('.md')])
            print(f"  📁 {folder_name}/ ({file_count} 个文件)")