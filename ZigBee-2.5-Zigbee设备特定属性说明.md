← [上一页: 2.4 获取设备属性(EpGet/EpGetAll)扩展说明](2.4-获取设备属性(EpGetEpGetAll)扩展说明) | [下一页: 2.5.1 ALM0001系列告警](ZigBee-2.5.1-ALM0001系列告警)

---

## 2.5 Zigbee设备特定属性说明

ZigBee设备的属性指的是LifeSmart设备模型里面定义的IO属性。有关LifeSmart设备模型请参考： 1.1 设备模型说明
，ZigBee设备的IO口命名规范请参考： 1.2 ZigBee设备规格 - ZigBee设备IO的命名规则 。

ZigBee设备的属性大部分都可以在LifeSmart已有的设备属性规格里面找到，但也存在一些特殊的，需要额外说明的属性，这些属性我们将在本章节列出来说明。有关常规的属性可以直接参考：
《LifeSmart智慧设备规格属性说明》 。

### 2.5.1 ALM0001系列告警

ALM0001系列告警是电池电量类告警，在ZigBee Cluster定义里面，0x0001特指PowerConfiguration。ALM0001系列告警其IO名称的组成为 "
ALM0001+endpoint" ，例如： "ALM00011"，"ALM00012"。

ALM0001系列告警其Value值定义如下：

| 第Bit位 | Description描述                                                                            |
|:------|:-----------------------------------------------------------------------------------------|
| 0     | BatteryVoltageMinThreshold or BatteryPercentageMinThreshold reached for Battery Source 1 |
| 1     | BatteryVoltageThreshold1 or BatteryPercentageThreshold1 reached for Battery Source 1     |
| 2     | BatteryVoltageThreshold2 or BatteryPercentageThreshold2 reached for Battery Source 1     |
| 3     | BatteryVoltageThreshold3 or BatteryPercentageThreshold3 reached for Battery Source 1     |
| 10    | BatteryVoltageMinThreshold or BatteryPercentageMinThreshold reached for Battery Source 2 |
| 11    | BatteryVoltageThreshold1 or BatteryPercentageThreshold1 reached for Battery Source 2     |
| 12    | BatteryVoltageThreshold2 or BatteryPercentageThreshold2 reached for Battery Source 2     |
| 13    | BatteryVoltageThreshold3 or BatteryPercentageThreshold3 reached for Battery Source 2     |
| 20    | BatteryVoltageMinThreshold or BatteryPercentageMinThreshold reached for Battery Source 3 |
| 21    | BatteryVoltageThreshold1 or BatteryPercentageThreshold1 reached for Battery Source 3     |
| 22    | BatteryVoltageThreshold2 or BatteryPercentageThreshold2 reached for Battery Source 3     |
| 23    | BatteryVoltageThreshold3 or BatteryPercentageThreshold3 reached for Battery Source 3     |
| 30    | Mains power supply lost/unavailable (ie, device is running on battery)                   |

### 2.5.2 ALM0009系列告警

ALM0009系列告警是ZigBee专用告警类告警，在ZigBee Cluster定义里面，0x0009特指Alarm。  
ALM0009系列告警其IO名称的组成为 "ALM0009+endpoint" ，例如： "ALM00091"，"ALM00092"。

ALM0009系列告警的Value值定义如下：

Value组成：DEVICE_CLUSTER(2个bytes) + ALARM_CODE(1个byte)，其中DEVICE_CLUSTER为高位，ALARM_CODE为低位。

- **DEVICE_CLUSTER**: 特指发生告警的设备类型，例如门锁类设备，其DEVICE_CLUSTER的值为 "0101"
- **ALARM_CODE**: 为具体错误码，定义如下：

| Alarm Code                                 | Alarm Condition                                   |
|:-------------------------------------------|:--------------------------------------------------|
| **DoorLock Group (Device_Cluster=0x0101)** |                                                   |
| `0x00`                                     | Deadbolt Jammed                                   |
| `0x01`                                     | Lock Reset to Factory Defaults                    |
| `0x02`                                     | Reserved                                          |
| `0x03`                                     | RF Module Power Cycled                            |
| `0x04`                                     | Tamper Alarm - wrong code entry limit             |
| `0x05`                                     | Tamper Alarm - front escutcheon removed from main |
| `0x06`                                     | Forced Door Open under Door Locked Condition      |

### 2.5.3 门锁ALM告警

门锁告警特指ZigBee门锁设备的告警，ALM告警其IO名称的组成为 "ALM+endpoint" ，例如："ALM1"，"ALM2"。

其Value值定义如下：

| Attribute Bit Number (第Bit位) | Description描述                     |
|:-----------------------------|:----------------------------------|
| 0                            | UnknownOrMfgSpecific              |
| 1                            | LockFailureInvalidPINorID         |
| 2                            | LockFailureInvalidSchedule        |
| 3                            | UnlockFailureInvalidPINorID       |
| 4                            | UnlockFailureInvalidSchedule      |
| 5                            | Non-Access User Operational Event |

注：门锁ALM告警IO仅存在于ZigBee门锁设备下面。

### 2.5.4 动态/门禁感应器ALM告警

ZigBee动态/门禁感应器ALM告警特指ZigBee动态或门禁感应器的告警，ALM告警其IO名称的组成为 "ALM+endpoint" ，例如： "ALM1"，"
ALM2"。

其Value值定义如下：

| Attribute Bit Number (第Bit位) | Meaning             | Values                                                                              |
|:-----------------------------|:--------------------|:------------------------------------------------------------------------------------|
| 0                            | Alarm1              | 1 - opened or alarmed / 0 - closed or not alarmed                                   |
| 1                            | Alarm2              | 1 - opened or alarmed / 0 - closed or not alarmed                                   |
| 2                            | Tamper              | 1 - Tampered / 0 - Not tampered                                                     |
| 3                            | Battery             | 1 - Low battery / 0 - Battery OK                                                    |
| 4                            | Supervision reports | 1 - Reports / 0 - Does not report                                                   |
| 5                            | Restore reports     | 1 - Reports restore / 0 - Does not report restore                                   |
| 6                            | Trouble             | 1 - Trouble/Failure / 0 - OK                                                        |
| 7                            | AC Mains            | 1 - AC/Mains fault / 0 - AC/Mains OK                                                |
| 8                            | Test                | 1 - Sensor is in test mode / 0 - Sensor is in operation mode                        |
| 9                            | Battery Defect      | 1 - Sensor detects a defective battery / 0 - Sensor battery is functioning normally |

注：动态/门禁ALM告警IO仅存在于ZigBee动态/门禁设备下面。

### 2.5.5 ALM0FA0系列告警

ALM0FA0系列告警是FUKI IO门锁类告警。ALM0FA0系列告警其IO名称的组成为"ALM0FA0+endpoint" ，例如： "ALM0FA01"，"ALM0FA02"。

ALM0FA0系列告警其Value值定义如下：  
Value值占用4个Bytes，0xXXYYAABB。 (XX是高位,BB是低位)Byte(XX)表示门锁的开关状态；

- 0x01: OPEN - 0x02: KEEP - 0x03: CLOSE

Byte(YY)表示门磁的吸合状态；- 0x01: 表示开，即没有吸合- 0x02: 表示关，即已经吸合  
当Byte(AA)值为 0~9 时，表示是Master Id，这时候Byte(BB)值表示用户Id；  
当Byte(AA)值为0xff时，表示辅助信息，这时候Byte(BB)值表示特定告警信息，具体定义如下：

| BB告警定义 | Description描述             |
|:-------|:--------------------------|
| `0xF0` | O/C按钮操作 (O/C ボタン操作)       |
| `0xF1` | 拇指转动操作 (サムターン操作)          |
| `0xF2` | 远程控制操作(控制中) (リモコン操作(検討中)) |
| `0xF3` | 远程操作 (リモート操作)             |
| `0xF4` | 主子操作 (メインサブ操作)            |
| `0xF5` | 自动锁定 (自動施錠)               |
| `0xF6` | 通过触摸数字键盘进行锁定 (テンキータッチで施錠) |
| `0xF7` | 认证失败告警 (認証失敗警報)           |
| `0xF8` | 清除告警 (こじあけ警報)             |
| `0xF9` | 低压警报 (低電圧警報)              |
| `0xFA` | 解锁失败 (開錠失敗)               |
| `0xFB` | 保持失败 (Keep 失敗)            |
| `0xFC` | 锁定失败 (施錠失敗)               |
| `0xFE` | 门传感器通知 (ドアセンサー通知)         |
| `0xFF` | 获取状态 (状態取得)               |

### 2.5.6 动态/门禁感应器ALM_T告警

ZigBee动态/门禁感应器ALM_T告警特指ZigBee动态或门禁感应器的防撬告警，ALM_T告警其IO名称的组成为 "ALM_T+endpoint" ，例如： "
ALM_T1"，"ALM_T2"。

其Val值定义如下：

| Val值 | Meaning |
|:-----|:--------|
| 1    | 有防撬告警   |
| 0    | 没有告警    |

注：动态/门禁ALM_T告警IO仅存在于ZigBee动态/门禁设备下面。

### 2.5.7 A警报

A指示警报信息，一般A属性都是由ZigBee设备原始的ALM属性推导而出。  
A警报其IO名称的组成为 "A+endpoint" ，例如： "A1"，"A2"。

其Val值定义如下：

| Val值 | Meaning |
|:-----|:--------|
| 1    | 有警报     |
| 0    | 没有警报    |

注：A警报IO一般存在与ZigBee的感应器设备。


---

← [上一页: 2.4 获取设备属性(EpGet/EpGetAll)扩展说明](2.4-获取设备属性(EpGetEpGetAll)扩展说明) | [下一页: 2.5.1 ALM0001系列告警](ZigBee-2.5.1-ALM0001系列告警)

[📋 返回目录](Home)