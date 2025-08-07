# LifeSmart HACS for Home Assistant Wiki

欢迎访问 LifeSmart HACS 集成的 Wiki 文档！

这个 Wiki 包含了 LifeSmart IoT 设备的详细技术文档和 API 规范，已按功能模块精细拆分成 260+ 个页面，便于查找和阅读。

## 📚 主要文档分类

### 🌐 [云平台服务接口 (Cloud Platform API)](cloud-platform-api/1.-介绍)
核心的 LifeSmart 云平台 API 接口文档 (107个页面)
- [基础概念和认证](cloud-platform-api/1.-介绍)
- [用户授权系统](cloud-platform-api/3.-智能应用获取用户授权)
- [API 接口规范](cloud-platform-api/4.5-接口定义)  
- [核心接口定义](cloud-platform-api/4.5.4-EpAdd-添加设备)
- [WebSocket 实时通信](cloud-platform-api/7.3.Websocket认证)
- [事件系统](cloud-platform-api/7.5.事件格式)

### ⚡ [ZigBee API](zigbee-api/1.概述)
ZigBee 设备的专用 API 接口文档 (55个页面)
- [ZigBee设备模型](zigbee-api/1.1-设备模型说明)
- [控制接口和动作](zigbee-api/2.1-控制ZigBee设备(ZigBeeCtl))
- [特定功能定义](zigbee-api/2.5-Zigbee设备特定属性说明)

### 🎮 [SPOT遥控器API](spot-remote-api/1.前言)
超级碗设备的遥控器控制API文档 (84个页面)
- [前言](spot-remote-api/1.前言)
- [交互流程图](spot-remote-api/2.LifeSmart超级碗(SPOT)OpenAPI交互流程图)
- [遥控器管理接口](spot-remote-api/接口定义-GetCategory)
- [按键控制和红外码管理](spot-remote-api/接口定义-SendKeys)

### 🔧 [设备规格说明 (Device Specifications)](device-specifications/1.-说明)
详细的设备规格和属性说明文档 (14个页面)
- [设备模型说明](device-specifications/1.-说明)
- [各类设备规格定义](device-specifications/5.-设备属性定义)
- [技术参数附录](device-specifications/3.2-动态颜色DYN定义)

## 🔍 快速导航

### 常用入口页面
- [云平台完整目录](zigbee-api/目录总览) - 云平台API完整目录
- [云平台介绍](cloud-platform-api/1.-介绍) - 云平台介绍和使用流程
- [核心API接口总览](cloud-platform-api/4.5-接口定义) - 核心API接口总览
- [遥控器API入口](spot-remote-api/3.LifeSmart遥控器API介绍) - 遥控器API入口

### 重要技术概念
- [设备模型说明](spot-remote-api/4.4-设备模型说明) - 理解设备数据结构
- [API请求签名方法](cloud-platform-api/4.2.1-签名算法) - API请求签名方法
- [WebSocket实时通信认证](cloud-platform-api/7.3.Websocket认证) - 实时通信认证
- [ZigBee设备属性模型详解](zigbee-api/1.1-设备模型说明) - 设备属性模型详解

### 设备类型参考
- [开关设备规格](spot-remote-api/2.2-开关系列(Switch-Series)) - 开关设备规格
- [传感器规格](spot-remote-api/2.6-感应器系列(Sensor-Series)) - 传感器规格
- [温控器规格](cloud-platform-api/2.9-温控器系列(Thermostat-Series)) - 温控器规格
- [门锁规格](cloud-platform-api/2.8-智能门锁(Smart-Door-Lock)) - 门锁规格

## 📖 关于本项目

这是一个为 Home Assistant 开发的 LifeSmart IoT 设备集成，支持通过 HACS (Home Assistant Community Store) 安装。

### 主要特性
- 🌐 支持云端和本地两种连接模式
- 🏠 广泛的 LifeSmart 设备支持
- 🌍 多语言界面 (中文/英文)
- 🧪 完整的测试套件 (667个测试用例)
- 🔄 向后兼容至 HA 2022.12.0
- 📦 HACS 兼容的发布流程

### 项目信息
- **GitHub Repository**: [lifesmart-HACS-for-hass](https://github.com/MapleEve/lifesmart-HACS-for-hass)
- **HACS**: 通过 HACS 搜索 "LifeSmart" 安装
- **当前版本**: v25.08.1
- **Wiki页面数**: 260+

### 🚀 快速开始

请参考项目主页的 README.md 文件获取安装和配置说明。

---

> 这个 Wiki 包含了 LifeSmart 设备的详细技术文档和 API 规范，供开发者和高级用户参考。所有文档都按功能模块进行了细致拆分，便于查找和阅读。每个页面都包含导航链接，方便在相关页面间跳转。