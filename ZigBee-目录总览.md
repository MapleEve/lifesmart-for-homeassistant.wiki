← [上一页: LifeSmart云平台 ZigBee API (v2.4)](LifeSmart云平台-ZigBee-API-(v2.4)) | [下一页: 1.概述](ZigBee-1.概述)

---

## 目录

-
    1. 概述

    - [1.1 设备模型说明](#11-设备模型说明)
    - [1.2 ZigBee设备规格](#12-zigbee设备规格)
    - [1.3 ZigBee设备IO属性列表](#13-zigbee设备io属性列表)
-
    2. 接口(Interface)

    - [2.1 控制ZigBee设备(ZigBeeCtl)](#21-控制zigbee设备zigbeectl)
      - [2.1.1 请求定义](#211-请求定义)
      - [2.1.2 范例](#212-范例)
      - [2.1.3 动作(act)定义](#213-动作act定义)
    - [2.2 添加ZigBee设备(EpAdd)扩展说明](#22-添加zigbee设备epadd扩展说明)
        - [2.2.1 请求定义](#221-请求定义)
        - [2.2.2 扩展参数(optarg)说明](#222-扩展参数optarg说明)
        - [2.2.3 范例](#223-范例)
    - [2.3 移除ZigBee设备(EpRemove)扩展说明](#23-移除zigbee设备epremove扩展说明)
        - [2.3.1 请求定义](#231-请求定义)
        - [2.3.2 扩展参数(optarg)说明](#232-扩展参数optarg说明)
        - [2.3.3 范例](#233-范例)
    - [2.4 获取设备属性(EpGet/EpGetAll)扩展说明](#24-获取设备属性epgetepgetall扩展说明)
    - [2.5 Zigbee设备特定属性说明](#25-zigbee设备特定属性说明)
        - [2.5.1 ALM0001系列告警](#251-alm0001系列告警)
        - [2.5.2 ALM0009系列告警](#252-alm0009系列告警)
        - [2.5.3 门锁ALM告警](#253-门锁alm告警)
        - [2.5.4 动态/门禁感应器ALM告警](#254-动态门禁感应器alm告警)
        - [2.5.5 ALM0FA0系列告警](#255-alm0fa0系列告警)
        - [2.5.6 动态/门禁感应器ALM_T告警](#256-动态门禁感应器alm_t告警)
        - [2.5.7 A警报](#257-a警报)
    - [2.6 Zigbee设备特定指令说明](#26-zigbee设备特定指令说明)
        - [2.6.1 FUKI IO Smart DoorLock](#261-fuki-io-smart-doorlock)
    - [2.7 Zigbee设备特定常量定义](#27-zigbee设备特定常量定义)
        - [2.7.1 DoorLock](#271-doorlock)
-
    3. ZigBee设备列表


---

← [上一页: LifeSmart云平台 ZigBee API (v2.4)](LifeSmart云平台-ZigBee-API-(v2.4)) | [下一页: 1.概述](ZigBee-1.概述)

[📋 返回目录](Home)