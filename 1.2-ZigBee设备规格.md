← [上一页: 1.1 设备模型说明](ZigBee-1.1-设备模型说明) | [下一页: 1.3 ZigBee设备IO属性列表](1.3-ZigBee设备IO属性列表)

---

## 1.2 ZigBee设备规格

ZigBee设备规格(devtype)：

ZigBee设备在LifeSmart设备体系中规格有如下两种类型：

1. ZG#MODEL_NAME
2. ZGAAAABBBBCCCC

示例：ZG#SAMSUNG
SDS_365p#在获取到ModelName的情况下，将显示ModelName。ModelName的最大可显示长度是17个字符，若超过17个字符，则将显示截断前16个字符 + '#'
，最后的'#'标识该ModelName是截断的。

示例：ZG11520104000A

在获取不到ModelName的情况下，将显示原始编码类型，具体定义如下：

- **AAAA**: ManufacturerCode，厂商编码 例如 1152为 Door Lock厂商
- **BBBB**: Profile Id 例如 0104为 ZigBee Home Automation
- **CCCC**: Device Id, 例如 000A为 Door Lock

### ZigBee设备IO的命名规则

ZigBee设备的设备属性(IO口)都已经映射到LifeSmart的设备模型，只是由于ZigBee设备可能会有多路(endpoint)
相同设备属性，因此ZigBee设备的设备属性命名是 “IOn” ，其n指示第几路(endpoint)，例如 "O1" 指示第一路开关，"O2"
指示第二路开关。因此具体设备属性规格参考需要去除掉n，例如想要查询 "O1" 这个设备属性的具体规格，需要参考 "O"
设备属性规格定义，设备属性规格定义请参考《LifeSmart智慧设备规格属性说明》。

### ZigBee设备IO的命名规则

ZigBee设备的设备属性(IO口)都已经映射到LifeSmart的设备模型，只是由于ZigBee设备可能会有多路(endpoint)
相同设备属性，因此ZigBee设备的设备属性命名是 “IOn” ，其n指示第几路(endpoint)，例如 "O1" 指示第一路开关，"O2"
指示第二路开关。因此具体设备属性规格参考需要去除掉n，例如想要查询 "O1" 这个设备属性的具体规格，需要参考 "O"
设备属性规格定义，设备属性规格定义请参考《LifeSmart智慧设备规格属性说明》。


---

← [上一页: 1.1 设备模型说明](ZigBee-1.1-设备模型说明) | [下一页: 1.3 ZigBee设备IO属性列表](1.3-ZigBee设备IO属性列表)

[📋 返回目录](Home)