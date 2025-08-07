← [上一页: 2.5.1 ALM0001系列告警](ZigBee-2.5.1-ALM0001系列告警) | [下一页: 2.5.3 门锁ALM告警](ZigBee-2.5.3-门锁ALM告警)

---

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


---

← [上一页: 2.5.1 ALM0001系列告警](ZigBee-2.5.1-ALM0001系列告警) | [下一页: 2.5.3 门锁ALM告警](ZigBee-2.5.3-门锁ALM告警)

[📋 返回目录](Home)