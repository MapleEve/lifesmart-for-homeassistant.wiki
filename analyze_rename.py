#!/usr/bin/env python3
"""
重命名 Wiki 文件脚本
根据文件内容和来源文档添加适当的前缀，避免文件名冲突
"""
import os
import re

def analyze_file_source(filename, content):
    """分析文件来源和类型，返回建议的前缀"""
    
    # 检查文件内容关键词来判断来源文档
    if any(keyword in content for keyword in ["ZigBee", "zigbee", "ALM0001", "ExecuteDoorLockCommand"]):
        return "ZigBee"
    elif any(keyword in content for keyword in ["超级碗", "SPOT", "遥控器", "红外码", "GetCategory"]):
        return "SPOT"
    elif any(keyword in content for keyword in ["设备规格", "Outlet Series", "Switch Series", "插座系列", "开关系列"]):
        return "DeviceSpec"
    elif any(keyword in content for keyword in ["云平台服务", "智能应用API", "EpAdd", "EpGet", "appkey", "usertoken"]):
        return "CloudAPI"
    else:
        # 通过文件名模式判断
        if any(pattern in filename for pattern in ["ZigBee", "zigbee"]):
            return "ZigBee"
        elif any(pattern in filename for pattern in ["超级碗", "SPOT", "遥控器", "红外"]):
            return "SPOT"
        elif any(pattern in filename for pattern in ["设备", "规格", "属性"]):
            return "DeviceSpec"
        else:
            return "CloudAPI"

def get_content_based_name(filename, content, source_prefix):
    """基于内容生成更具描述性的文件名"""
    
    # 移除原来的通用名称，生成更具体的名称
    base_name = filename.replace('.md', '')
    
    # 特殊处理一些通用名称
    if base_name == "目录":
        return f"{source_prefix}-目录总览"
    elif base_name == "Note":
        return f"{source_prefix}-重要说明"
    elif "范例" in base_name and len(base_name) < 10:
        return f"{source_prefix}-{base_name}"
    elif "请求信息" in base_name:
        return f"{source_prefix}-请求信息格式"
    elif "回复信息" in base_name:
        return f"{source_prefix}-回复信息格式"
    elif "返回数据说明" in base_name:
        return f"{source_prefix}-返回数据说明"
    elif base_name.startswith("接口定义-"):
        # 超级碗接口定义
        return f"SPOT-{base_name}"
    elif re.match(r'^\d+\.\d+\.\d+', base_name):
        # 数字编号的文件，保持原名但加前缀
        return f"{source_prefix}-{base_name}"
    elif base_name in ["1.概述", "1.-介绍", "1.前言", "1.-说明"]:
        return f"{source_prefix}-{base_name}"
    else:
        # 对于已经比较具体的文件名，如果长度够长就保持，否则加前缀
        if len(base_name) > 15 or any(specific in base_name for specific in ["EpAdd", "EpGet", "开关系列", "插座系列", "ZigBee"]):
            return base_name
        else:
            return f"{source_prefix}-{base_name}"

def rename_files():
    """重命名所有wiki文件"""
    
    rename_mapping = {}
    
    # 获取所有md文件
    md_files = [f for f in os.listdir('.') if f.endswith('.md') and f != 'Home.md']
    
    for filename in md_files:
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # 分析来源
            source_prefix = analyze_file_source(filename, content)
            
            # 生成新文件名
            new_name = get_content_based_name(filename, content, source_prefix)
            new_filename = f"{new_name}.md"
            
            # 避免重复
            counter = 1
            original_new_filename = new_filename
            while new_filename in rename_mapping.values() or (new_filename != filename and os.path.exists(new_filename)):
                new_filename = f"{new_name}-{counter}.md"
                counter += 1
            
            if new_filename != filename:
                rename_mapping[filename] = new_filename
                print(f"规划重命名: {filename} -> {new_filename}")
                
        except Exception as e:
            print(f"处理文件 {filename} 时出错: {e}")
            continue
    
    return rename_mapping

if __name__ == "__main__":
    print("分析 Wiki 文件并生成重命名计划...")
    rename_mapping = rename_files()
    
    print(f"\n共找到 {len(rename_mapping)} 个文件需要重命名")
    
    # 保存重命名映射到文件
    with open('rename_mapping.txt', 'w', encoding='utf-8') as f:
        for old, new in rename_mapping.items():
            f.write(f"{old} -> {new}\n")
    
    print("重命名计划已保存到 rename_mapping.txt")