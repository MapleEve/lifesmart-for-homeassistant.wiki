#!/usr/bin/env python3
"""
将子目录文件移动到根目录，GitHub Wiki不支持子目录
使用前缀命名来组织文件
"""
import os
import shutil

def flatten_wiki_structure():
    """将所有子目录文件移动到根目录"""
    
    directories = ['cloud-platform-api', 'zigbee-api', 'spot-remote-api', 'device-specifications']
    moved_count = 0
    
    for dir_name in directories:
        if os.path.exists(dir_name):
            print(f"处理目录: {dir_name}/")
            
            # 获取目录中的所有 .md 文件
            for filename in os.listdir(dir_name):
                if filename.endswith('.md'):
                    old_path = os.path.join(dir_name, filename)
                    
                    # 创建新文件名，使用目录名作为前缀
                    if dir_name == 'cloud-platform-api':
                        prefix = 'CloudAPI-'
                    elif dir_name == 'zigbee-api':
                        prefix = 'ZigBee-'
                    elif dir_name == 'spot-remote-api':
                        prefix = 'SPOT-'
                    elif dir_name == 'device-specifications':
                        prefix = 'DeviceSpec-'
                    
                    new_filename = prefix + filename
                    new_path = new_filename
                    
                    try:
                        # 移动文件到根目录
                        shutil.move(old_path, new_path)
                        moved_count += 1
                        print(f"✓ 移动: {old_path} -> {new_path}")
                    except Exception as e:
                        print(f"✗ 移动失败 {old_path}: {e}")
            
            # 删除空目录
            try:
                os.rmdir(dir_name)
                print(f"✓ 删除空目录: {dir_name}/")
            except Exception as e:
                print(f"⚠ 删除目录失败 {dir_name}: {e}")
    
    print(f"\\n移动完成，共处理 {moved_count} 个文件")
    return moved_count

if __name__ == "__main__":
    print("开始扁平化 GitHub Wiki 结构...")
    moved_count = flatten_wiki_structure()
    print("\\n所有文件现在都在根目录中，使用前缀区分类别")