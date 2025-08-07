← [上一页: 2.5.3 门锁ALM告警](ZigBee-2.5.3-门锁ALM告警) | [下一页: 2.5.5 ALM0FA0系列告警](CloudAPI-2.5.5-ALM0FA0系列告警)

---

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


---

← [上一页: 2.5.3 门锁ALM告警](ZigBee-2.5.3-门锁ALM告警) | [下一页: 2.5.5 ALM0FA0系列告警](CloudAPI-2.5.5-ALM0FA0系列告警)

[📋 返回目录](Home)